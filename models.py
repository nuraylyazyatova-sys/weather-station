class Measurement:
    def __init__(self, city, temp, humidity):
        self._city = city
        self._temp = temp
        self._humidity = humidity

    def __str__(self):
        return f"{self._city}: {self._temp} °C, влажность {self._humidity}%"

    def is_hot(self):
        return self._temp > 30