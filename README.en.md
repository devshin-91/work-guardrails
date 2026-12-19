# work-guardrails

[한국어](README.md)

A global Claude Code skill for scope management, pre-completion verification, context drift detection, and timeout handling across all tasks (coding, documentation, research, browser, etc.).

## Structure

| File | Role |
|---|---|
| `SKILL.md` | Detailed checklists. Loaded via `/work-guardrails` |
| `~/.claude/CLAUDE.md` guardrail section | Core rules. Auto-loaded every conversation |

`CLAUDE.md` holds the rules, `SKILL.md` holds the procedures. `CLAUDE.md` stays concise (under 200 lines), `SKILL.md` goes into detail as needed.

## Topics Covered

1. **Scope management** — report scope before starting, no out-of-scope work, ask before expanding, read approved scope literally, map and ask before deleting or moving, confirm your reading of ambiguous instructions first, and even on open-ended cleanup requests never make shortening the wording the default
2. **Verification** — run code and tests, confirm symbols exist, check for regressions, no swallowed errors
3. **When verification is impossible** — state what could not be verified, never claim "done" without it
4. **Volatile information** — model IDs, APIs, prices, CLI flags, etc.: never trust training knowledge, search instead
5. **Document vs code conflict** — code is the source of truth, except CLAUDE.md behavioral rules
6. **Explanation and approval** — explain results, don't proceed without user confirmation
7. **Complexity management** — no premature abstraction, clean diffs
8. **Context drift detection** — same error for 5+ turns triggers a full-context re-read; when told about an unrequested change, compare every change with the approved wording, and don't apologise for or offer to change what was done exactly as requested
9. **Timeout/hang handling** — classify into 4 causes, then respond accordingly

## Usage

Automatic: the CLAUDE.md guardrail rules apply to every conversation.

For detailed checklists:
```
/work-guardrails
```

## Contributors

| Name | Role |
|---|---|
| [@devshin-91](https://github.com/devshin-91) | Guardrail rule design, volatile info rule proposal, acceptance criteria, all decisions |
| Claude (Opus 4.6) | Research, implementation, loop-engineering pipeline execution, clean-room review |

## Verification History

- loop-engineering pipeline (Research, Build, Perf): all stages VERIFIED_PASS
- Clean-room review: 11 findings, 7 fixed, 4 judged as intended design
- anti-slop guard.py: PASS (2 false positives in SKILL.md: conceptual examples)

## References

The rules in this skill originate from the author's hands-on experience and were substantiated with the sources below.

### Volatile Information Verification (F1)

- [Stop Coding Agents Writing Retired Model IDs](https://since.dev/guides/stop-coding-agent-retired-model-ids) — guide on retired model IDs
- [Why your AI coding agent uses outdated information](https://research.meetless.ai/stale-context/) — stale knowledge benchmark (page marked DRAFT)

### Document vs Code Conflict (F2)

- [Claude Code: Stale CLAUDE.md Priority Behavior](https://smartscope.blog/en/blog/claude-md-agents-md-stale-instructions-override-code-2026/) — stale instruction files override code 90.1% of the time
- [Coding Agents Follow Stale Instruction Files](https://stackchief.com/blog/Study:%20Coding%20Agents%20Follow%20Stale%20Instruction%20Files%20Over%20the%20Code) — secondary coverage of the same finding

### API/Symbol Hallucination Prevention (F3)

- [How to Stop AI Coding Agents Hallucinating APIs](https://www.itechguides.com/fix-hallucinated-apis-and-breaking-changes-in-ai-coding-agents/) — hallucination prevention guide
- [Hallucinated APIs & versions](https://www.vietanh.dev/books/ml-handbook/05-failure-modes/05-hallucinated-apis) — failure mode taxonomy

### CLAUDE.md Length Management (F4)

- [escuadra PR #167](https://github.com/tovmassian/escuadra/pull/167) — 497 to 164 lines reduction
- [dialed.run PR #219](https://github.com/ddteeter/dialed.run/pull/219) — CLAUDE.md split-out example (brief's "8,434 to 2,431 words" unverified)

### Hook-Based Enforcement (F5, out of scope, for reference)

- [claude-code-guardrails](https://github.com/stephennmiller/claude-code-guardrails) — blast-radius guard, secret-scan hooks
- [graph-agent-core PR #59](https://github.com/truongpx396/agent-core-demo/pull/59) — PostToolUse hook running ruff (repo renamed from agent-core-demo)

## License

[MIT](LICENSE)
