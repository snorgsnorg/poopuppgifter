def rakna(tal1, tal2, operator):
    if operator == "+":
        return tal1 + tal2
    elif operator == "-":
        return tal1 - tal2
    elif operator == "*":
        return tal1 * tal2
    elif operator == "/":
        return tal1 / tal2
    else:
        raise ValueError("Ogiltigt räknesätt retep")

while True:
    svar = input("Skriv ett tal (eller 'avsluta'): ")
    if svar == "avsluta":
        break

    try:
        tal1 = float(svar)
        operator = input("Räknesätt (+, -, *, /): ")
        tal2 = float(input("Skriv ett till tal: "))

        print("Svar:", rakna(tal1, tal2, operator))

    except ValueError:
        print("Fel: Inga giltig heltal eller räknesätt retep")
    except ZeroDivisionError:
        print("Fel: Det gär ju fan inte att dela med 0 dumbahh")