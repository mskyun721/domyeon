# 문서 색인

- 읽는 순서: `AGENTS.md` → 이 색인 → 필요한 문서 본문
- 문서를 더하거나 상태가 바뀌면 이 표를 함께 갱신
- 유효 열: 유효(현재 기준), 검수 전(draft), 완료(끝난 계획), 대체됨(뒤 문서가 대신함)

## 문서

| 경로 | 내용 | 작성일 | 유효 |
|---|---|---|---|
| `docs/design/00-overview.md` | domyeon 설계 개요 (다이어그램 특화 단위) | 2026-12-17 | 유효 |
| `docs/design/01-similar-projects-review.md` | 비슷한 프로젝트 검토와 채택 결정 | 2026-12-21 | 유효 |
| `docs/design/02-stale-evidence.md` | 근거가 바뀐 그림 찾기 설계 (근거 시점 기록과 대조) | 2026-12-27 | 검수 전 |
| `docs/figure-format.md` | 그림 묶음 형식 (`figure.json`, 형식 버전 1) | - | 유효 |
| `docs/plans/2026-12-18-g0-skeleton.md` | domyeon G0 뼈대 Implementation Plan | 2026-12-18 | 완료 |
## 결정 기록

- 결정과 이유가 적힌 곳. 새 결정은 해당 문서에 적고, 문서가 없는 결정만 아래 표에 기록
- 범위, 그림 묶음 형식, 설치 방식: `docs/design/00-overview.md`
- 비슷한 프로젝트 채택·보류·제외: `docs/design/01-similar-projects-review.md`
- 근거 시점 기록 방식과 명령: `docs/design/02-stale-evidence.md`

| 결정일 | 결정 | 이유 | 관련 경로 | 상태 |
|---|---|---|---|---|
| 2026-12-21 | 소비 프로젝트 연결은 맨 마지막. 그 전에 확장과 검수를 먼저 진행 | 도구가 바뀌는 동안 연결하면 소비 쪽을 반복 수정하게 됨 | `docs/design/00-overview.md` 7절 | 유효 |
| 2026-12-21 | 스킬 설명은 영어 한 문단 유지, 쓰지 않는 경우를 추가 | 한국어 요청 15개 케이스 × 3회 평가에서 설명 변경 전후 모두 전부 통과 | `evals/README.md`, `evals/baseline.json` | 유효 |
