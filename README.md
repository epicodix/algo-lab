# 🚀 Polyglot Algorithm Lab (Go & Python)

이 프로젝트는 Go와 Python을 활용하여 알고리즘 및 자료구조를 학습하고 실전 문제를 풀이하는 공간입니다. 
**Gemini CLI**는 이 파일을 읽고 아래의 운영 규칙을 엄격히 준수하여 새로운 문제를 추가합니다.

---

## 🏗️ 프로젝트 구조 (Directory Structure)
- **`problems/` (문제지)**: 문제 설명, 입출력 예시, 그리고 가장 중요한 **[독해 전략(Reading Logic)]**을 포함한 마크다운(.md) 파일.
- **`solutions/` (해설지)**: 
    - `python/`: Python 정답 코드 + 논리 흐름 주석.
    - `go/`: Go 정답 코드 + 자료형 및 성능 최적화 주석.
- **`docs/`**: 공통 알고리즘 이론 및 학습 인덱스(`INDEX.md`).

---

## 🛠️ 새로운 문제 추가 워크플로우 (New Problem Workflow)
사용자가 `카테고리 > 문제명`을 제시하면, Gemini는 다음 단계를 자동으로 수행합니다:

### 1. 문제지 생성 (`problems/<category>/<name>.md`)
- 문제를 정의하고, **[독해 전략]** 섹션을 반드시 포함합니다. 
- 독해 전략에는 "이 키워드를 보고 어떤 수학적/알고리즘적 직관을 떠올려야 하는지"를 명시합니다.

### 2. 해설지 생성 (`solutions/<lang>/<category>/<name>.<ext>`)
- Python과 Go 두 언어로 정답 코드를 작성합니다.
- 코드 내부에 **[논리 구조]**를 주석으로 상세히 설명합니다.
- Go는 `go test`가 가능하도록, Python은 `pytest`가 가능하도록 구조를 유지합니다.

### 3. 인덱스 업데이트 (`docs/INDEX.md`)
- 새로운 문제를 해당 카테고리에 리스트업하여 학습 진척도를 관리합니다.

---

## 🧪 실행 및 검증
- **Go**: `cd solutions/go && go test ./...`
- **Python**: `cd solutions/python && pytest .`

---
*Last Updated: 2026-02-27*
*Note: 이 README는 Gemini CLI의 운영 가이드를 겸합니다.*
