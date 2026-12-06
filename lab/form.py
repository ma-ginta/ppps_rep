from datetime import datetime

from lab.models import DuplicateResultError, Indicator, Result


class LabForm:
    def __init__(self, patient: str, created_at: datetime):
        self.patient = patient
        self.created_at = created_at
        self._results: list[Result] = []

    @property
    def results(self) -> list[Result]:
        return list(self._results)

    def add_result(self, indicator: Indicator, value: float,
                   taken_at: datetime) -> Result:
        if any(r.indicator.name == indicator.name for r in self._results):
            raise DuplicateResultError(
                f"Результат для «{indicator.name}» уже є в бланку"
            )
        result = Result(indicator, value, taken_at)
        self._results.append(result)
        return result

    def show(self) -> list[str]:
        return [r.format() for r in self._results]

    def deviations(self) -> list[Result]:
        return [r for r in self._results if r.is_abnormal()]