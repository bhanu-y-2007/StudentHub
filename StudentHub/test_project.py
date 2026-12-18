
from project import (
    calculate_grade,
    get_result_status,
    get_performance_remark
)

from helpers import validate_name, validate_age, validate_marks


def test_calculate_grade():
    assert calculate_grade(95) == "A+"
    assert calculate_grade(85) == "A"
    assert calculate_grade(75) == "B"
    assert calculate_grade(65) == "C"
    assert calculate_grade(55) == "D"
    assert calculate_grade(40) == "F"


def test_grade_boundaries():
    assert calculate_grade(90) == "A+"
    assert calculate_grade(80) == "A"
    assert calculate_grade(70) == "B"
    assert calculate_grade(60) == "C"
    assert calculate_grade(50) == "D"


def test_result_status():
    assert get_result_status(50) == "Pass"
    assert get_result_status(75) == "Pass"
    assert get_result_status(49) == "Fail"
    assert get_result_status(0) == "Fail"


def test_performance_remark():
    assert get_performance_remark(95) == "Excellent"
    assert get_performance_remark(80) == "Very Good"
    assert get_performance_remark(60) == "Good"
    assert get_performance_remark(40) == "Needs Improvement"


def test_validate_name():
    assert validate_name("Ravi") is True
    assert validate_name("") is False
    assert validate_name("   ") is False


def test_validate_age():
    assert validate_age(1) is True
    assert validate_age(120) is True
    assert validate_age(0) is False
    assert validate_age(121) is False


def test_validate_marks():
    assert validate_marks(0) is True
    assert validate_marks(100) is True
    assert validate_marks(50) is True
    assert validate_marks(-1) is False
    assert validate_marks(101) is False
