import sys
import pathlib
import pytest

# Ensure local package is importable when running tests from the venv
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from core.grades import GPAT


def test_gpat_four_point():
    assert GPAT(59, 4).conv_value() == 0
    assert GPAT(60, 4).conv_value() == 0.5
    assert GPAT(95, 4).conv_value() == 4.0
    assert GPAT(100, 4).conv_value() == 4.0
