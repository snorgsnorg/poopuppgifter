while True:
    try:
        tal = int(input("Skriv in ett heltal: "))
        break  
    except ValueError:
        print("FEL! Du måste skriva in ett heltal (inga bokstäver eller decimaltal). Försök igen.\n")

print(f"Du skrev in det giltiga talet: {tal}")