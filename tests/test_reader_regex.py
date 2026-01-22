import sys
import pathlib

# Ensure local package is importable when running tests from the venv
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from core.reader import Reader


def test_reader_regex_basic():
    # Create instance without running __init__ (avoids PdfReader file access)
    r = Reader.__new__(Reader)

    # Course pattern: code + some trailing characters
    courses = r.get_courses("ABC123   CourseNameX")
    assert isinstance(courses, list)

    # Grades pattern: match numeric grade after grade tokens
    grades = r.get_grades("0.0 0.0 85")
    # Flatten and check that a numeric grade was captured
    assert any("85" in str(g) for g in grades)
