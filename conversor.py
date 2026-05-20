def celsius_a_fahrenheit(c):
    return (c * 9 / 5) + 32


def fahrenheit_a_celsius(f):
    return (f - 32) * 5 / 9


def celsius_a_kelvin(c):
    return c + 273.15


if __name__ == "__main__":
    temp = float(input("Ingresa temperatura en Celsius: "))
    print(f"{temp}°C = {celsius_a_fahrenheit(temp):.2f}°F")
    print(f"{temp}°C = {celsius_a_kelvin(temp):.2f} K")
