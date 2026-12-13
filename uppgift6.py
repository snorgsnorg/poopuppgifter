def celsius_till_kelvin(celsius):
    if celsius < -273.15:
        raise ValueError("Temperaturen kan inte vara lägre än den absoluta nollpunkten (-273.15 °C).")
    return celsius + 273.15

try:
    print(celsius_till_kelvin(25))
    print(celsius_till_kelvin(-300))
except ValueError as fel:
    print(f"Fel: {fel}")