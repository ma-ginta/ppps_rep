from datetime import datetime

import pytest

from lab.form import LabForm
from lab.models import DuplicateResultError, Indicator, InvalidRangeError

NOW = datetime(2026, 12, 7, 9, 0)
HB = Indicator("Гемоглобін", "г/л", 120, 160)
GLU = Indicator("Глюкоза", "ммоль/л", 3.9, 5.5)


def make_form():
    return LabForm("Іваненко І.І.", NOW)


def test_add_result():
    form = make_form()
    result = form.add_result(HB, 140, NOW)
    assert result.value == 140
    assert len(form.results) == 1


def test_show_form_with_marks():
    form = make_form()
    form.add_result(HB, 105, NOW)
    form.add_result(GLU, 6.4, NOW)
    lines = form.show()
    assert lines[0].endswith("↓")
    assert lines[1].endswith("↑")


def test_deviations_only():
    form = make_form()
    form.add_result(HB, 140, NOW)   
    form.add_result(GLU, 6.4, NOW)  
    deviations = form.deviations()
    assert len(deviations) == 1
    assert deviations[0].indicator.name == "Глюкоза"


def test_duplicate_result_rejected():
    form = make_form()
    form.add_result(GLU, 5.0, NOW)
    with pytest.raises(DuplicateResultError):
        form.add_result(GLU, 5.2, NOW)


def test_invalid_range_rejected():
    with pytest.raises(InvalidRangeError):
        Indicator("Тест", "од.", 10, 5)


def test_boundary_values_are_normal():
    form = make_form()
    low = form.add_result(HB, 120, NOW)      
    high = form.add_result(GLU, 5.5, NOW)   
    assert not low.is_abnormal()
    assert not high.is_abnormal()
    assert form.deviations() == []