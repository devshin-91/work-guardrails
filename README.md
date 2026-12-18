# work-guardrails

[English](README.en.md)

Claude Code 전역 스킬. 모든 작업(코딩, 문서, 리서치, 브라우저 등)에서 범위 관리, 완료 전 검증, 맥락 이탈 감지, 타임아웃 대응을 돕는다.

## 구조

| 파일 | 역할 |
|---|---|
| `SKILL.md` | 상세 체크리스트. `/work-guardrails`로 로드 |
| `CLAUDE.section.md` | 핵심 규칙. `~/.claude/CLAUDE.md`에 붙여 넣으면 매 대화 시작 때 자동 로드 |
| `hooks/remind.py` | 훅 스크립트(선택). 매 턴 짧은 상기문을 넣고, 맥락 압축 뒤 핵심 규칙을 다시 넣는다 |

`CLAUDE.md`가 규칙, `SKILL.md`가 절차. `CLAUDE.md`는 간결하게(200줄 이내), `SKILL.md`는 필요한 만큼 상세하게.

## 다루는 주제

1. **범위 관리** — 시작 전 범위 보고, 범위 밖 작업 금지, 확장 시 허락
2. **검증** — 코드 실행·테스트, 심볼 존재 확인, 회귀 확인, 오류 삼키기 금지
3. **검증 불가 시** — 뭘 검증 못 했는지 명시, "완료" 금지
4. **변동 정보** — 모델 ID, API, 가격, CLI 플래그 등은 훈련 지식을 믿지 않고 검색
5. **문서와 코드 충돌** — 코드가 현재 상태, 단 CLAUDE.md 행동 지시는 예외
6. **설명과 승인** — 결과 설명 후 사용자 확인 없이 다음 단계로 안 감
7. **복잡도 관리** — 조기 추상화 금지, diff 위생
8. **맥락 이탈 감지** — 5턴 이상 같은 오류면 전체 흐름 재점검
9. **타임아웃·행 대응** — 4가지 원인 분류 후 대응

## 설치

### 1. 스킬 받기

```bash
git clone https://github.com/devshin-91/work-guardrails ~/.claude/skills/work-guardrails
```

Windows에서는 `~` 대신 `%USERPROFILE%\.claude\skills\work-guardrails`에 받는다.

여기까지 하면 `/work-guardrails`로 상세 체크리스트를 부를 수 있다. Claude가 스킬 설명에 맞는 상황이라고 판단하면 스스로 부르기도 한다.

### 2. 핵심 규칙 자동 적용

`CLAUDE.section.md`의 내용을 `~/.claude/CLAUDE.md` 끝에 붙여 넣는다. 파일이 없으면 새로 만든다. 편집기로 붙여 넣어도 되고, macOS·Linux·Git Bash에서는 아래 명령으로 덧붙일 수 있다.

```bash
cat ~/.claude/skills/work-guardrails/CLAUDE.section.md >> ~/.claude/CLAUDE.md
```

`~/.claude/CLAUDE.md`는 모든 대화 시작 때 자동으로 읽힌다. 이 단계를 건너뛰면 자동 적용되는 규칙이 없고, 스킬을 부를 때만 적용된다.

### 3. 훅으로 매 턴 상기 (선택)

`CLAUDE.md`는 대화 시작 때 한 번 들어간다. 대화가 길어지면 초반에 들어간 지시가 덜 지켜질 수 있으므로, 훅으로 매 턴 짧은 상기문을 넣을 수 있다.

`~/.claude/settings.json`의 `"hooks"`에 아래 두 항목을 넣는다. 이미 `"hooks"`가 있으면 그 안에 합친다. Windows에서는 `python3`을 `python`으로 바꾼다.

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

| 훅 | 언제 | 넣는 내용 |
|---|---|---|
| `UserPromptSubmit` | 사용자가 메시지를 보낼 때마다 | 범위 보고, 범위 밖 작업 전 질문, 완료 전 검증, 확인 전 다음 단계 금지를 담은 상기문 한 단락 |
| `SessionStart` (`compact`) | 맥락이 압축된 직후 | `CLAUDE.section.md` 전체 |

- 두 훅 모두 표준 출력을 Claude의 맥락에 넣는 Claude Code 동작을 쓴다([hooks 문서](https://code.claude.com/docs/en/hooks)). 스크립트는 Python 표준 라이브러리만 쓴다.
- 비용: 상기문은 매 턴 한국어 약 200자가 맥락에 더해진다. 압축 훅은 압축할 때마다 `CLAUDE.section.md` 전체(약 2,000자)를 더한다.
- `SessionStart` 훅은 보험이다. 공식 문서는 사용자 수준 `~/.claude/CLAUDE.md`가 압축 뒤에도 남는지 명시하지 않는다. 남는다면 같은 규칙이 한 번 더 들어간다. 필요 없으면 이 항목은 빼도 된다.
- 끄기: `settings.json`에서 해당 항목을 지운다. 모든 훅을 끄려면 `"disableAllHooks": true`를 쓴다.
- 설정 파일을 고치면 보통 바로 반영된다. 반영되지 않으면 Claude Code를 다시 시작한다. 등록된 훅은 `/hooks`에서 볼 수 있다.

## 사용법

자동 적용: 설치 2단계를 마치면 `CLAUDE.md`의 "작업 가드레일" 규칙이 모든 대화에 적용된다. 3단계 훅을 걸면 매 턴 상기문이 함께 들어간다.

상세 체크리스트가 필요할 때:
```
/work-guardrails
```

## 기여자

| 이름 | 역할 |
|---|---|
| [@devshin-91](https://github.com/devshin-91) | 가드레일 규칙 설계, 변동 정보 규칙 제안, 검증 기준 정의, 모든 의사결정 |
| Claude(Opus 5.5) | 리서치, 구현, loop-engineering 파이프라인 실행, 클린룸 리뷰 |

## 검증 이력

- loop-engineering 파이프라인(Research → Build → Perf) 전 단계 VERIFIED_PASS
- 클린룸 리뷰 완료: 11건 발견, 7건 수정, 4건 의도된 설계로 수정 불요
- anti-slop guard.py 통과 (SKILL.md 오탐 2건: 개념 예시로 판정)

## 레퍼런스

이 스킬의 규칙은 사용자의 실무 경험에서 출발했고, 아래 자료로 근거를 보강했다.

### 변동 정보 검증 (F1)

- [Stop Coding Agents Writing Retired Model IDs](https://since.dev/guides/stop-coding-agent-retired-model-ids) — 모델 ID 퇴역 가이드
- [Why your AI coding agent uses outdated information](https://research.meetless.ai/stale-context/) — 에이전트의 오래된 지식 벤치마크 (페이지에 DRAFT 표시)

### 문서 vs 코드 충돌 (F2)

- [Claude Code: Stale CLAUDE.md Priority Behavior](https://smartscope.blog/en/blog/claude-md-agents-md-stale-instructions-override-code-2026/) — 오래된 지침 파일이 코드보다 우선되는 현상 (90.1%)
- [Coding Agents Follow Stale Instruction Files](https://stackchief.com/blog/Study:%20Coding%20Agents%20Follow%20Stale%20Instruction%20Files%20Over%20the%20Code) — 같은 현상의 2차 보도

### API/심볼 환각 방지 (F3)

- [How to Stop AI Coding Agents Hallucinating APIs](https://www.itechguides.com/fix-hallucinated-apis-and-breaking-changes-in-ai-coding-agents/) — 환각 방지 가이드
- [Hallucinated APIs & versions](https://www.vietanh.dev/books/ml-handbook/05-failure-modes/05-hallucinated-apis) — 실패 모드 분류

### CLAUDE.md 길이 관리 (F4)

- [escuadra PR #167](https://github.com/tovmassian/escuadra/pull/167) — 497→164줄 축소 사례
- [dialed.run PR #219](https://github.com/ddteeter/dialed.run/pull/219) — CLAUDE.md 분리 사례 (brief의 "8,434→2,431단어"는 미검증)

### 훅 기반 강제 (F5, 범위 밖 참고)

- [claude-code-guardrails](https://github.com/stephennmiller/claude-code-guardrails) — blast-radius guard, secret-scan 훅
- [graph-agent-core PR #59](https://github.com/truongpx396/agent-core-demo/pull/59) — PostToolUse 훅으로 ruff 실행 (리포가 agent-core-demo에서 개명됨)

## 라이선스

[MIT](LICENSE)
