# Contributing and safe changes

This repository serves a live website and several connected applications. A change that looks correct in a preview can still expose user data or break another application sharing the Supabase project.

## Required workflow

1. Work on a feature branch. Do not push unreviewed changes directly to `main`.
2. Open a pull request and complete the repository pull-request checklist.
3. Read the full diff, not just the AI-generated summary. Verify every changed file and dependency.
4. For database changes, inspect existing grants, RLS policies, triggers, functions, and dependent applications before changing them.
5. Run CodeQL and the relevant functional tests. Do not merge while required checks fail or are still running.
6. Have the repository owner review security-sensitive changes.
7. Deploy to preview first. Test sign-in, sign-out, account recovery, normal-user isolation, administrator permissions, and important public forms before promoting to production.

## Rules for AI-assisted or generated code

- AI-generated code is a draft, not an approval or a security review.
- Do not accept generated dependencies, scripts, workflow files, database policies, or secrets without inspecting them.
- Never put service-role keys, secret API keys, passwords, OAuth client secrets, or webhook secrets in browser code or Git.
- Never trust client-side role flags, hidden controls, or user-editable profile metadata for authorization.
- Do not add broad CORS rules, permissive RLS policies, `SECURITY DEFINER` functions, or public storage buckets to make a feature work.
- Escape untrusted output and validate URL schemes before creating links.
- Keep changes small, testable, and reversible. Do not rewrite unrelated files as part of a feature.

## Production protection

The owner should configure GitHub branch protection for `main`: require pull requests, require at least one approving review, require review from CODEOWNERS for protected paths, dismiss stale approvals, require the CodeQL check, and block force pushes and branch deletion. CODEOWNERS and this document do not enforce those repository settings by themselves.
