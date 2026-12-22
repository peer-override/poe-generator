import json

from .construction.generator import generate_case
from .protocol.inputs import paired_inputs
from .protocol.prompts import BASELINE_PROMPT
from .realization.render import render_case


def main():
    case = render_case(generate_case())
    print(json.dumps({"prompt": BASELINE_PROMPT, "case": case, "inputs": paired_inputs(case)}, indent=2))


if __name__ == "__main__":
    main()
