from models import Measurement

assert Measurement("Шымкент", 35, 20).is_hot() is True
assert Measurement("Астана", 30, 50).is_hot() is False
print("Все тесты пройдены")