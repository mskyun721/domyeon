# domyeon — Agent Guide

이 저장소 자체를 개발할 때 모든 CLI 호스트가 읽는 공통 규칙. 사용자 프로젝트에 설치되는 지침은 `skills/fig-diagram/` 안에 있고 이 파일과 별개.

## 범위

- 다이어그램(플로우차트, 스윔레인, ERD, 소프트웨어·시스템·네트워크 아키텍처)을 그리고 점검하는 스킬(`fig-diagram`)
- 문서 도구 없이 단독으로 동작. 그림 내용을 외부 렌더 서비스로 보내지 않음
- 넣지 않는 것: 문서 작성·게시(drafthouse 담당), 개발 검증(gatejigi 담당), MCP 연동
- 읽는 순서: 이 파일 → `docs/INDEX.md`(문서 색인과 결정 기록) → 필요한 문서 본문. 대상 파일이 정해진 1~2개 수정이면 그 파일만 읽음
- 설계: `docs/design/00-overview.md`. 그림 묶음 형식(다른 도구와의 계약)은 `docs/figure-format.md`

## 테스트

```bash
python -m pip install pytest ruff
python -m pytest -q
python -m ruff check .
python -m ruff format --check .
python skills/fig-diagram/scripts/domyeon.py doctor
python skills/fig-diagram/scripts/domyeon.py check examples
```

- Python 3.10 과 3.13 에서 통과해야 함 (CI 기준)
- 표준 라이브러리만 사용. 런타임 의존성을 추가하지 않음
- 코드 변경은 테스트를 먼저 작성
- 테스트 결과가 화면 유무나 실행 계정에 따라 달라지지 않게 유지
- 렌더를 바꾸면 `examples/` 를 다시 렌더해 PNG 를 눈으로 확인

## 작업 방식

- 다른 사람의 스킬을 설치하거나 코드를 복사하지 않음. 기능을 분석해 새로 작성하고 `docs/design/01-similar-projects-review.md` 5절에 기록
- 표준 스킬 구조(`skills/<이름>/`, `.claude-plugin/`)만 사용. 자체 설치 명령과 잠금 파일을 두지 않음
- `figure.json` 형식을 바꾸면 형식 버전과 `docs/figure-format.md` 를 함께 갱신. drafthouse 가 이 형식을 읽음
- 커밋, push 는 사용자가 요청할 때만
- `SKILL.md` 의 `description` 을 바꾸면 `evals/README.md` 의 평가를 실행해 기준선과 비교 (모델 호출 비용 발생, 실행 전 사용자 확인)
- 사용법이 바뀌면 `README.md` 와 `CHANGELOG.md` 갱신. README 에는 현재 사용법만 기록
- 문서는 개조식으로 작성하고 항목은 명사형으로 끝냄. 코드·명령·인용문은 예외
- 공개 저장소. 근무처를 식별할 수 있는 이름·주소·메일, 비밀값을 추적 파일과 커밋 메시지에 쓰지 않음

## 저장소 지도

| 경로 | 내용 |
|---|---|
| `skills/fig-diagram/SKILL.md` | 그리기 절차 |
| `skills/fig-diagram/references/` | 그림 종류별 규칙 |
| `skills/fig-diagram/scripts/domyeon.py` | 명령 진입점(`doctor`, `render`, `convert`, `diff`, `text`, `record`, `check`) |
| `skills/fig-diagram/scripts/lib/domyeon/` | 라이브러리 |
| `.claude-plugin/` | 플러그인 선언과 마켓플레이스 목록 |
| `examples/` | 종류별 예시 그림 묶음 |
| `docs/design/` | 설계 문서와 비슷한 프로젝트 검토 |
| `docs/figure-format.md` | 그림 묶음 형식 |
| `evals/` | 스킬 호출 여부 평가 케이스와 기준선. 실행 방법은 `evals/README.md` |
| `tests/` | 테스트 |
