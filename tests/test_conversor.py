from conversor import celsius_a_fahrenheit, fahrenheit_a_celsius, celsius_a_kelvin


def test_celsius_a_fahrenheit():
    assert celsius_a_fahrenheit(0) == 32
    assert celsius_a_fahrenheit(100) == 212


def test_fahrenheit_a_celsius():
    assert fahrenheit_a_celsius(32) == 0
    assert fahrenheit_a_celsius(212) == 100


def test_celsius_a_kelvin():
    assert celsius_a_kelvin(0) == 273.15
    assert celsius_a_kelvin(-273.15) == 0
