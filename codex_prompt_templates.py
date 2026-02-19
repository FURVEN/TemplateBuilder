from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class PromptTemplate:
    """목적별 프롬프트 템플릿."""

    name: str
    template: str

    def render(self, **kwargs: str) -> str:
        """템플릿 변수로 완성된 프롬프트 문자열을 반환합니다."""
        return self.template.format(**kwargs)


PROMPT_TEMPLATES: Dict[str, PromptTemplate] = {
    "translation": PromptTemplate(
        name="번역",
        template=(
            "당신은 전문 번역가입니다.\n"
            "[원문 언어]: {source_lang}\n"
            "[목표 언어]: {target_lang}\n"
            "[톤/스타일]: {tone}\n"
            "[원문]:\n{text}\n\n"
            "요구사항:\n"
            "1) 의미를 왜곡하지 말 것\n"
            "2) 고유명사는 원문 병기\n"
            "3) 결과만 출력\n"
        ),
    ),
    "summary": PromptTemplate(
        name="요약",
        template=(
            "다음 문서를 {length} 분량으로 요약해 주세요.\n"
            "[독자]: {audience}\n"
            "[형식]: {format}\n\n"
            "문서:\n{text}\n\n"
            "요구사항:\n"
            "- 핵심 주장 3개를 bullet로 제시\n"
            "- 마지막에 '실행 포인트' 2개 추가\n"
        ),
    ),
    "blog_post": PromptTemplate(
        name="블로그 글 초안",
        template=(
            "다음 주제로 블로그 글을 작성해 주세요.\n"
            "[주제]: {topic}\n"
            "[타깃 독자]: {audience}\n"
            "[목표 길이]: {length}\n"
            "[SEO 키워드]: {keywords}\n"
            "[톤]: {tone}\n\n"
            "구성 요구사항:\n"
            "1) 도입\n"
            "2) 핵심 내용(소제목 3개 이상)\n"
            "3) 실전 팁\n"
            "4) 결론 + CTA\n"
        ),
    ),
    "code_generation": PromptTemplate(
        name="코드 생성",
        template=(
            "아래 요구사항을 충족하는 {language} 코드를 작성해 주세요.\n"
            "[목적]: {goal}\n"
            "[입력]: {input_spec}\n"
            "[출력]: {output_spec}\n"
            "[제약조건]: {constraints}\n\n"
            "추가 요구사항:\n"
            "- 함수/클래스 수준 주석 포함\n"
            "- 예외 처리 포함\n"
            "- 사용 예시 1개 제공\n"
        ),
    ),
    "qa_generation": PromptTemplate(
        name="Q&A 생성",
        template=(
            "다음 자료를 바탕으로 학습용 Q&A를 생성해 주세요.\n"
            "[난이도]: {difficulty}\n"
            "[문항 수]: {count}\n"
            "[형식]: {format}\n\n"
            "자료:\n{text}\n\n"
            "출력 형식:\n"
            "Q1. ...\nA1. ...\n"
        ),
    ),
}


def build_prompt(purpose: str, **kwargs: str) -> str:
    """purpose 키에 맞는 템플릿을 렌더링합니다."""
    if purpose not in PROMPT_TEMPLATES:
        supported = ", ".join(sorted(PROMPT_TEMPLATES.keys()))
        raise ValueError(f"지원하지 않는 purpose입니다: {purpose}. 사용 가능: {supported}")

    return PROMPT_TEMPLATES[purpose].render(**kwargs)
