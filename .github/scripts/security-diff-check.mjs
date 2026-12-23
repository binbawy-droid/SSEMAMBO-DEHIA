import { execFileSync } from "node:child_process";

const diff = execFileSync("git", [
  "diff", "--no-ext-diff", "--unified=0", "origin/main...HEAD", "--",
  "*.html", "*.js", "*.mjs", "*.cjs"
], { encoding: "utf8" });

const rules = [
  ["Dynamic code execution", /\beval\s*\(|\bnew\s+Function\s*\(/i],
  ["Document write", /\bdocument\s*\.\s*write(?:ln)?\s*\(/i],
  ["JavaScript URL", /(?:href|src)\s*=\s*["'][^"']*javascript\s*:/i],
  ["Inline event handler", /\son[a-z]{3,}\s*=\s*["']/i],
  ["Potential hard-coded private key", /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/i]
];

const failures = [];
for (const line of diff.split("\n")) {
  if (!line.startsWith("+") || line.startsWith("+++")) continue;
  const added = line.slice(1);
  for (const [label, pattern] of rules) {
    if (pattern.test(added)) failures.push({ label, line: added.trim().slice(0, 220) });
  }
}

if (failures.length) {
  console.error("Security diff guard failed. Review these newly added lines:");
  for (const item of failures) console.error(`- ${item.label}: ${item.line}`);
  process.exit(1);
}
console.log("Security diff guard passed: no prohibited patterns found in added HTML/JavaScript lines.");
