# TemplateBuilder

`CodexBatchProcessor` 기반으로 **목적별 프롬프트를 표준화**해서 재사용할 수 있도록 템플릿 모듈을 제공합니다.

## 추가된 구성

- `codex_prompt_templates.py`
  - 목적(`purpose`)별 템플릿 보관
  - 템플릿 변수 치환(`build_prompt`)
- `prompt_template_variables.csv`
  - purpose별 템플릿 변수 목록/설명/예시
  - 프롬프트 입력값 준비 시 체크리스트로 사용

지원 목적 키:

- `translation` (번역)
- `summary` (요약)
- `blog_post` (블로그 초안)
- `code_generation` (코드 생성)
- `qa_generation` (Q&A 생성)

## 사용 예시

```python
import os
from codex_prompt_templates import build_prompt

# 질문에 포함된 CodexBatchProcessor를 import 했다고 가정
# from your_batch_module import CodexBatchProcessor

output_dir = "codex_test_outputs"
os.makedirs(output_dir, exist_ok=True)

prompt_1 = build_prompt(
    "translation",
    source_lang="English",
    target_lang="Korean",
    tone="비즈니스 문서",
    text="Please review the attached contract by Friday.",
)

prompt_2 = build_prompt(
    "summary",
    length="5문장",
    audience="실무자",
    format="bullet",
    text="긴 문서 본문...",
)

tasks = [
    (prompt_1, os.path.join(output_dir, "translation.txt")),
    (prompt_2, os.path.join(output_dir, "summary.txt")),
]

processor = CodexBatchProcessor(model="gpt-5.2", max_workers=2)
processor.run_batch(tasks)
```

## 템플릿 확장 방법

`codex_prompt_templates.py`의 `PROMPT_TEMPLATES` 딕셔너리에 아래 형태로 항목을 추가하면 됩니다.

```python
"new_purpose": PromptTemplate(
    name="새 목적",
    template="요구사항: {text}",
)
```

그 후 `build_prompt("new_purpose", text="...")`로 호출하면 됩니다.


## 실행해서 파일로 저장하기

아래 명령을 실행하면 `prompt_template_variables.csv`의 example 값을 사용해 목적별 샘플 프롬프트를 `generated_prompts/` 폴더에 저장합니다.

```bash
python generate_prompt_files.py
```

생성 파일 예시:

- `generated_prompts/translation_sample_prompt.txt`
- `generated_prompts/summary_sample_prompt.txt`
- `generated_prompts/blog_post_sample_prompt.txt`
- `generated_prompts/code_generation_sample_prompt.txt`
- `generated_prompts/qa_generation_sample_prompt.txt`
