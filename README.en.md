# work-guardrails

[한국어](README.md)

A global Claude Code skill for scope management, pre-completion verification, context drift detection, and timeout handling across all tasks (coding, documentation, research, browser, etc.).

## Structure

| File | Role |
|---|---|
| `SKILL.md` | Detailed checklists. Loaded via `/work-guardrails` |
| `CLAUDE.section.md` | Core rules. Paste into `~/.claude/CLAUDE.md` to have them loaded at the start of every conversation |
| `hooks/remind.py` | Hook script (optional). Adds a short reminder on every turn and re-adds the core rules after context compaction |

`CLAUDE.md` holds the rules, `SKILL.md` holds the procedures. `CLAUDE.md` stays concise (under 200 lines), `SKILL.md` goes into detail as needed.

## Topics Covered

1. **Scope management** — report scope before starting, no out-of-scope work, ask before expanding
2. **Verification** — run code and tests, confirm symbols exist, check for regressions, no swallowed errors
3. **When verification is impossible** — state what could not be verified, never claim "done" without it
4. **Volatile information** — model IDs, APIs, prices, CLI flags, etc.: never trust training knowledge, search instead
5. **Document vs code conflict** — code is the source of truth, except CLAUDE.md behavioral rules
6. **Explanation and approval** — explain results, don't proceed without user confirmation
7. **Complexity management** — no premature abstraction, clean diffs
8. **Context drift detection** — same error for 5+ turns triggers a full-context re-read
9. **Timeout/hang handling** — classify into 4 causes, then respond accordingly

## Installation

### 1. Get the skill

```bash
git clone https://github.com/devshin-91/work-guardrails ~/.claude/skills/work-guardrails
```

On Windows, clone into `%USERPROFILE%\.claude\skills\work-guardrails` instead of `~`.

This is enough to load the detailed checklists with `/work-guardrails`. Claude may also load the skill on its own when a task matches the skill description.

### 2. Apply the core rules automatically

Append the contents of `CLAUDE.section.md` to the end of `~/.claude/CLAUDE.md` (create the file if it does not exist). Paste it in an editor, or on macOS, Linux or Git Bash run:

```bash
cat ~/.claude/skills/work-guardrails/CLAUDE.section.md >> ~/.claude/CLAUDE.md
```

`~/.claude/CLAUDE.md` is read automatically at the start of every conversation. Skip this step and no rules apply automatically; they apply only when the skill is loaded.

The rules are written in Korean.

### 3. Remind on every turn with hooks (optional)

`CLAUDE.md` enters the context once, at the start of a conversation. In a long conversation, instructions from the start can be followed less closely, so a hook can add a short reminder on every turn.

Add the two entries below under `"hooks"` in `~/.claude/settings.json`. If `"hooks"` already exists, merge them into it. On Windows, replace `python3` with `python`.

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          { "type": "command", "command": "python3 ~/.claude/skills/work-guardrails/hooks/remind.py turn", "timeout": 10 }
        ]
      }
    ],
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [
          { "type": "command", "command": "python3 ~/.claude/skills/work-guardrails/hooks/remind.py compact", "timeout": 10 }
        ]
      }
    ]
  }
}
```

| Hook | When | What it adds |
|---|---|---|
| `UserPromptSubmit` | Every time the user sends a message | One paragraph (in Korean) reminding Claude to report scope, ask before out-of-scope work, verify before claiming completion, and wait for confirmation before the next step |
| `SessionStart` (`compact`) | Right after the context is compacted | The whole of `CLAUDE.section.md` |

- Both hooks rely on Claude Code adding a hook's standard output to Claude's context ([hooks docs](https://code.claude.com/docs/en/hooks)). The script uses only the Python standard library.
- Cost: the reminder adds about 200 Korean characters to the context on every turn. The compaction hook adds all of `CLAUDE.section.md` (about 2,000 characters) at each compaction.
- The `SessionStart` hook is insurance. The official docs do not state whether the user-level `~/.claude/CLAUDE.md` stays after compaction. If it does, the same rules are added once more. Leave this entry out if you do not need it.
- To turn them off, delete the entries from `settings.json`. To turn off all hooks, use `"disableAllHooks": true`.
- Edits to the settings file are usually picked up right away. If not, restart Claude Code. Registered hooks are listed in `/hooks`.

## Usage

Automatic: after installation step 2, the CLAUDE.md guardrail rules apply to every conversation. With the step 3 hooks, a reminder is added on every turn as well.

For detailed checklists:
```
/work-guardrails
```

## Contributors

| Name | Role |
|---|---|
| [@devshin-91](https://github.com/devshin-91) | Guardrail rule design, volatile info rule proposal, acceptance criteria, all decisions |
| Claude(Opus 5.5) | Research, implementation, loop-engineering pipeline execution, clean-room review |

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
