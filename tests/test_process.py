import sys
import pathlib
import pytest

# Ensure local package is importable when running tests from the venv
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from core.process import Process


def test_cal_avg_and_gpa():
    p = Process(4)
    hashed = [["90", "80"], ["IP", "P", "85"], ["APr", "70"], ["W", "IP"]]

    avg = p.cal_avg(hashed)
    assert avg == [85.0, 85.0, 72.0, 0.0]

    gpa = p.cal_gpa(avg)
    assert len(gpa) == 4
    assert gpa[0] == pytest.approx(3.0)
    assert gpa[2] == pytest.approx(1.7)
