from datetime import datetime

from lab.form import LabForm
from lab.models import DuplicateResultError, Indicator

now = datetime(2026, 12, 7, 9, 0)

hemoglobin = Indicator("Гемоглобін", "г/л", 120, 160)
glucose = Indicator("Глюкоза", "ммоль/л", 3.9, 5.5)
leukocytes = Indicator("Лейкоцити", "10^9/л", 4.0, 9.0)

form = LabForm("Іваненко І.І.", now)

print("=== Юз-кейс 1: додати результат у бланк ===")
for indicator, value in [(hemoglobin, 105), (glucose, 6.4), (leukocytes, 6.2)]:
    r = form.add_result(indicator, value, now)
    print(f"Додано: {r.indicator.name} = {r.value}")

print("\n=== Юз-кейс 2: бланк з позначками ===")
print(f"Пацієнт: {form.patient}, дата: {form.created_at:%d.%m.%Y %H:%M}")
for line in form.show():
    print(line)

print("\n=== Юз-кейс 3: лише відхилення ===")
for r in form.deviations():
    print(r.format())

print("\n=== Порушення правила: повторний результат ===")
try:
    form.add_result(glucose, 5.0, now)
except DuplicateResultError as e:
    print(f"Помилка: {e}")