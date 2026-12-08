# Multi-Agent GitHub Coordination and Rate-Safety Policy

**Effective date:** 2026-12-02  
**Repository:** `metsam-mastem/HAA-D-3`  
**Status:** Proposed operating policy; adopt across sibling repositories after owner review.

## Purpose

More than one ChatGPT account/model may work on the same GitHub account and repositories. This policy minimizes overlapping writes, duplicate work, excessive API traffic, and accidental rate-limit escalation. It cannot guarantee that GitHub will never impose a limit; GitHub's secondary limits are partly undisclosed and may change.

## 1. Coordination model

### Single-writer rule
- Assign one active writer/agent per repository for mutative operations during a work window.
- For a given path, only one agent may edit at a time. A writer must re-fetch the file/branch head immediately before mutation.
- Use distinct, descriptive agent branches. Never force-push, reset, or move a shared branch.
- Do not write directly to `main` while another agent's branch or PR is actively changing the same scope. Prefer a branch and PR for review.
- Reserve issue numbers or work packages before creating issues. Search existing open/closed issues to avoid duplicates.
- A change should be small, coherent, and have one owner. Do not batch unrelated documentation rewrites.

### Work reservation note
Before a work session, leave a brief coordination note (issue/PR comment or shared log) with agent label, repository, branch, paths and work-package IDs, intent, expected finish and status. Release the reservation when complete. If no common communication channel exists, avoid overlapping files and use a uniquely named branch/path.

## 2. Conservative API pacing

GitHub documents primary authenticated REST limits plus secondary limits, including concurrency, endpoint point budgets and content-creation limits. Budgets may be shared across credentials/actions associated with the same user; secondary limits are not fully disclosed.

For this project:
- **Serial requests:** no fan-out of simultaneous GitHub calls.
- **Read sparsely:** prefer one repository inventory/tree request and fetch only relevant files.
- **Write pacing:** wait at least 1 second between mutations; aim for no more than 10 mutations in a minute during shared work.
- **Avoid polling:** check workflow/PR status once after a meaningful wait or use event-driven updates.
- **Cache:** retain commit SHA, file blob SHA, branch, PR/run URL and reuse them rather than rereading unchanged data.
- **Conditional reads:** use ETag/If-None-Match or Last-Modified when supported.
- **Respect server guidance:** obey Retry-After, X-RateLimit-Reset and X-RateLimit-Remaining when exposed.
- **On 403/429/secondary-limit response:** stop writes and retries. Honor server guidance; otherwise wait at least one minute and back off. Never probe repeatedly.
- **No unauthorized workarounds:** do not rotate credentials, accounts, IPs or tokens to evade a limit.

## 3. Branch and file safety

- Branch naming: `agent/<scope>-<date>` or `audit/<scope>-<date>`.
- Before a write: fetch target branch HEAD and current file SHA; verify expected base.
- Use optimistic concurrency via file SHA/expected SHA where supported.
- If SHA mismatch, stop and reconcile; do not blindly retry with the new SHA.
- Do not delete, overwrite, merge, or close another agent's work without explicit coordination.
- Do not merge a PR merely because CI passes; review the diff, acceptance criteria and overlapping work.
- Protect `main`; prefer PRs and branch protection.
- Ensure generated artifacts are attributable to a commit and documented source/configuration.

## 4. Security and secret handling

- Never put PATs, OAuth tokens, app secrets, private keys, cookies or authorization headers in chat, issues, commits, logs or artifacts.
- Use least-privilege credentials and supported GitHub connector / Actions tokens as appropriate.
- Restrict Actions permissions (read-only by default; grant write only to jobs that need it).
- Do not create credentials or change account security settings as part of an audit.
- If a secret is exposed, stop, notify the owner, revoke/rotate it and follow the approved history-cleanup process.

## 5. Minimal operating checklist

- [ ] Identify whether another model/agent is currently editing the repository.
- [ ] Read latest branch/PR/work-package state with sparse, serial requests.
- [ ] Reserve a unique branch and paths.
- [ ] Check for duplicate issues and existing deliverables.
- [ ] Make only scoped, sequential changes.
- [ ] Run relevant CI once; avoid repeated polling.
- [ ] Report exact branch, commit, PR, tests, remaining gaps and blocked state.
- [ ] Release the reservation and update the continuity/handoff record.

## 6. Limits and non-guarantees

This policy reduces risk but cannot guarantee zero rate limiting or bans. GitHub thresholds and secondary limits may change. The authoritative response to rate limiting is to stop, honor headers and back off. Consult current GitHub REST API rate-limit, best-practice and troubleshooting documentation.
