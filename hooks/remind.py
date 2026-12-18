"""work-guardrails hook: prints guardrail text to stdout for Claude Code to add to context.

  remind.py turn     (UserPromptSubmit) a short reminder on every user message
  remind.py compact  (SessionStart, matcher "compact") the full CLAUDE.section.md after compaction

Plain stdout with exit code 0 is added to Claude's context for both events.
Standard library only. Output is written as UTF-8 regardless of the console code page.
"""
import os
import sys

TURN = (
    "[작업 가드레일] 시작 전에 할 것·하지 않을 것과 관찰 가능한 완료 기준을 보고하고 확인을 받는다. "
    "범위 밖 작업은 사유를 말하고 먼저 묻는다. "
    "\"완료\"라고 말하기 전에 실행·테스트로 검증하고, 검증하지 못한 것은 밝힌다. "
    "결과를 설명하고 사용자의 확인 없이 다음 단계로 넘어가지 않는다. "
    "상세 절차는 work-guardrails 스킬에 있다."
)

SECTION = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CLAUDE.section.md")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "turn":
        text = TURN
    elif mode == "compact":
        with open(SECTION, encoding="utf-8") as f:
            text = f.read()
    else:
        sys.stderr.write("usage: remind.py turn|compact\n")
        return 1
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.buffer.write(b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
