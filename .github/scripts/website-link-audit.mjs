import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

const files = execFileSync("git", ["ls-files", "*.html"], { encoding: "utf8" })
  .split("\n").filter(Boolean);
const htmlCache = new Map();
for (const file of files) htmlCache.set(file, fs.readFileSync(file, "utf8"));

const failures = [];
const ignoredSchemes = /^(?:https?:|mailto:|tel:|sms:|data:|blob:|javascript:)/i;

function resolvePage(source, rawPath) {
  let pathname;
  try { pathname = decodeURIComponent(rawPath); } catch { return null; }
  if (!pathname || pathname === "/") pathname = "/index.html";
  let candidate = pathname.startsWith("/")
    ? pathname.slice(1)
    : path.posix.join(path.posix.dirname(source), pathname);
  candidate = path.posix.normalize(candidate);
  if (candidate.endsWith("/")) candidate += "index.html";
  const options = candidate.endsWith(".html")
    ? [candidate]
    : [candidate, candidate + ".html", path.posix.join(candidate, "index.html")];
  return options.find(item => htmlCache.has(item)) || null;
}

for (const [file, html] of htmlCache) {
  const anchors = [...html.matchAll(/<a\b([^>]*)>/gi)];
  for (const match of anchors) {
    const attrs = match[1];
    const href = attrs.match(/\bhref\s*=\s*(["'])(.*?)\1/i);
    if (!href) {
      failures.push(`${file}: anchor without href attribute`);
      continue;
    }
    const raw = href[2].trim();
    if (!raw || raw === "#") {
      failures.push(`${file}: placeholder/empty link href=${JSON.stringify(raw)}`);
      continue;
    }
    if (raw.startsWith("#")) {
      const fragment = raw.slice(1);
      const ids = new Set([...html.matchAll(/\bid\s*=\s*(["'])(.*?)\1/gi)].map(x => x[2]));
      if (fragment && !ids.has(fragment)) failures.push(`${file}: missing fragment #${fragment}`);
      continue;
    }
    if (ignoredSchemes.test(raw) || raw.startsWith("//")) continue;
    let parsed;
    try { parsed = new URL(raw, "https://local.invalid"); }
    catch { failures.push(`${file}: invalid href ${raw}`); continue; }
    if (parsed.origin !== "https://local.invalid") continue;
    const target = resolvePage(file, parsed.pathname);
    if (!target) {
      failures.push(`${file}: internal destination not found: ${raw}`);
      continue;
    }
    if (parsed.hash) {
      const targetHtml = htmlCache.get(target);
      const ids = new Set([...targetHtml.matchAll(/\bid\s*=\s*(["'])(.*?)\1/gi)].map(x => x[2]));
      let fragment;
      try { fragment = decodeURIComponent(parsed.hash.slice(1)); } catch { fragment = parsed.hash.slice(1); }
      if (fragment && !ids.has(fragment)) failures.push(`${file}: ${raw} points to missing id in ${target}`);
    }
  }
}

if (failures.length) {
  console.error("Website link audit failed:");
  for (const failure of failures) console.error("- " + failure);
  process.exit(1);
}
console.log(`Website link audit passed: checked ${files.length} HTML pages and their static internal links/fragments.`);
