#!/usr/bin/env python3
"""신규 거래처 등록 점검 스킬 — 신규 거래처의 사업자 상태와 담당자 이메일·전화번호 유효성을 한 번에 점검해 등록 가능 여부를 판단합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
