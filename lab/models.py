from dataclasses import dataclass
from datetime import datetime


class LabFormError(Exception):
    """Базовий виняток модуля."""


class InvalidRangeError(LabFormError):
    """Референтний діапазон некоректний."""


class DuplicateResultError(LabFormError):
    """Результат для цього показника вже є в бланку."""


@dataclass(frozen=True)
class Indicator:
    name: str
    unit: str
    low: float
    high: float

    def __post_init__(self):
        if self.low >= self.high:
            raise InvalidRangeError(
                f"Нижня межа ({self.low}) має бути меншою за верхню ({self.high})"
            )


class Result:
    def __init__(self, indicator: Indicator, value: float, taken_at: datetime):
        self.indicator = indicator
        self.value = value
        self.taken_at = taken_at

    def status(self) -> str:
        if self.value < self.indicator.low:
            return "LOW"
        if self.value > self.indicator.high:
            return "HIGH"
        return "NORMAL"

    def is_abnormal(self) -> bool:
        return self.status() != "NORMAL"

    def mark(self) -> str:
        return {"LOW": "↓", "HIGH": "↑", "NORMAL": ""}[self.status()]

    def format(self) -> str:
        ind = self.indicator
        line = (
            f"{ind.name}: {self.value} {ind.unit} "
            f"(норма {ind.low}–{ind.high}) {self.mark()}"
        )
        return line.strip()