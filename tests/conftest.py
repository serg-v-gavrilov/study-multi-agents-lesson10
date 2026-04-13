"""
Shared pytest fixtures for lesson10 agent tests.

Використання:
    deepeval test run tests/
    deepeval test run tests/test_planner.py
"""

import json
import sys
from pathlib import Path

import pytest

# Додаємо корінь проєкту до sys.path, щоб імпортувати agents, config тощо
sys.path.insert(0, str(Path(__file__).parent.parent))


# ---------------------------------------------------------------------------
# Golden Dataset
# ---------------------------------------------------------------------------

@pytest.fixture(scope="session")
def golden_dataset() -> list[dict]:
    path = Path(__file__).parent / "golden_dataset.json"
    if not path.exists():
        pytest.skip(
            "golden_dataset.json не знайдено. Спочатку запустіть: python goldengen.py"
        )
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return data


@pytest.fixture(scope="session")
def happy_path_examples(golden_dataset) -> list[dict]:
    return [ex for ex in golden_dataset if ex["category"] == "happy_path"]


@pytest.fixture(scope="session")
def edge_case_examples(golden_dataset) -> list[dict]:
    return [ex for ex in golden_dataset if ex["category"] == "edge_case"]


@pytest.fixture(scope="session")
def failure_case_examples(golden_dataset) -> list[dict]:
    return [ex for ex in golden_dataset if ex["category"] == "failure_case"]
