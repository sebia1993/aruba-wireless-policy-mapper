# 저장소 유지보수 실행 원장

- 캠페인: 20261210-policymapper
- 대상: [sebia1993/aruba-wireless-policy-mapper](https://github.com/sebia1993/aruba-wireless-policy-mapper), GitHub 저장소 ID 1277470578
- 운영 기준: 공통 유지보수 지침 v1.2. 프로젝트 범위는 README, DEVELOPMENT, 사용자 가이드와 기존 회귀 테스트를 기준으로 확인.
- 기준: `main` / `f24ec3432e305210faed1f5a2d8bb21d09208f08`
- 작업 브랜치: `maintenance/auto-20261210-policymapper`
- 검증 대상 코드: `5fbab754137dde16cd8c5eeaaa4b3b90006cd68a` (원장만 추가하는 커밋은 같은 테스트된 코드 바이트를 포함)
- 이전 원격 보존 지점: 최초 캠페인. 다음 원격 조회에서 현재 브랜치 ref와 검증 실행을 대조.
- 상태: Windows 검증 대기 / 정식 배포 금지 / 신규 기능 0/1
- 최근 재분석: 2026-12-10 20:57 KST

| ID | 종류 | 실제 확인 및 완료 기준 | 상태 | 시도 | 검증 |
|---|---|---|---|---:|---|
| PM-001 | 최초 | 같은 의미의 Excel 헤더가 여러 개일 때 임의 대역을 선택하지 않고, 문제 열의 위치를 안내 | VERIFYING | 1 | 새 테스트 3개가 기준본에서 실패하고 수정본에서 통과. 관련 Python 19개와 Linux 전체 Python 385개 통과(1개 Windows 제외), Node 155개 통과 |
| PM-002 | 최초 | Windows 패키지 검증과 프리릴리스 정책 확인 | TODO | 0 | 기존 Release는 명시적 main 실행과 최신 정식 배포 전용. 제출된 변경으로 이 경로를 실행하지 않음 |
| PM-003 | 최초 | 필수 전체 점검 범위와 기존 미해결 확인 | TODO | 0 | 기존 변경·검증과 추가 근거를 대조. 실장비는 검증 범위 밖 |

## 기준 검증과 보안

- Connector에서 기준 SHA의 파일을 가져와 Git blob 해시를 대조했다. Connector 원시 blob의 LF 때문에 처음에 Windows 스크립트 줄바꿈 테스트가 실패했으며, 저장소 `.gitattributes`의 정상 체크아웃 규칙(`*.cmd text eol=crlf`) 적용 후 기준본 Python 382개 통과·Windows 1개 제외. 소스 변경으로 해결한 문제가 아니다.
- 잠금 파일 해시 검증으로 Python 의존성을 설치하고, Node 잠금 파일 기반 `npm ci --ignore-scripts` 실행. Node 155개 통과. 실제 장비·고객 데이터·비밀값을 사용하거나 원장에 기록하지 않았다.
- 변경된 코드/테스트와 원장만 원격 보존 대상. 사용자 지정 외부 배포나 메일 없음. 실장비·Windows 설치 검증 결과를 추정하지 않는다.
- 정식 발행 워크플로는 `main`에서만 실행되며 기존 제품용 태그를 보호한다. 우회·덮어쓰기 금지. PR Validation은 Windows 패키지를 검증하지만 그 ZIP을 산출물로 게시하는 단계가 없다.

## 점검 범위와 인계

| 영역 | 확인 상태 | 근거 |
|---|---|---|
| Excel 대역표·헤더 해석 | 검토 완료 | PM-001의 합성 오류 3종 및 기존 한국어/영어·마스크 테스트 |
| 합성 회귀·오프라인 편집기 | 자동 테스트 확인 | Linux 전체 Python 및 Node 검증 기록 |
| GUI·Web·SSH 수집·분석·내보내기 소스 전체 | 전수 점검 미완료 | 합성 회귀는 실행했으나 소스 전체 동작을 개별 검토하지 않음 |
| 의존성·보안 | 일부 확인 | 잠금 파일 기반 설치와 배포 경로 검토. 기존 Windows CI 검사 및 별도 코드 보안 전수 확인은 미완료 |
| Windows 빌드·배포 | 정책 확인, 빌드 검증 대기 | `.github/workflows/pr-validation.yml`, `.github/workflows/release.yml` |
| 실제 WLC | 해당 없음 | 실장비 연결은 이번 자동 유지보수 범위 밖 |

다음: 원격 브랜치 및 파일 해시를 확인하고, 병합하지 않는 Draft PR로 Windows 검증만 진행한다. Windows 결과와 게시 가능한 안전한 산출물 경로를 구분해 보고한다. 검증이 없는 후보는 발행하지 않는다.
