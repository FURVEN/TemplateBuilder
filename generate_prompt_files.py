import csv
from pathlib import Path
from typing import Dict

from codex_prompt_templates import PROMPT_TEMPLATES, build_prompt


def load_example_variables(csv_path: Path) -> Dict[str, Dict[str, str]]:
    """CSV에서 purpose별 example 값을 읽어 템플릿 변수 맵을 구성합니다."""
    purpose_vars: Dict[str, Dict[str, str]] = {}

    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            purpose = row["purpose"].strip()
            variable = row["variable"].strip()
            example = row["example"].strip()

            if purpose not in purpose_vars:
                purpose_vars[purpose] = {}
            purpose_vars[purpose][variable] = example

    return purpose_vars


def generate_prompt_files(csv_file: str = "prompt_template_variables.csv", output_dir: str = "generated_prompts") -> None:
    csv_path = Path(csv_file)
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    purpose_vars = load_example_variables(csv_path)

    for purpose in sorted(PROMPT_TEMPLATES.keys()):
        if purpose not in purpose_vars:
            raise ValueError(f"CSV에 purpose='{purpose}' 값이 없습니다.")

        prompt = build_prompt(purpose, **purpose_vars[purpose])
        output_path = out_dir / f"{purpose}_sample_prompt.txt"
        output_path.write_text(prompt, encoding="utf-8")
        print(f"[SAVED] {output_path}")


if __name__ == "__main__":
    generate_prompt_files()
