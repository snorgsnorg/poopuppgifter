def skapa_losenord(losenord):
    assert len(losenord) >= 8, "Lösenordet måste vara minst 8 tecken långt."
    assert losenord != "12345678", "Lösenordet får inte vara '12345678'."
    print("Lösenordet har skapats!")

for test_losenord in ["hej", "12345678", "SuperSecretDiddyPassword67"]:
    try:
        print(f"Testar '{test_losenord}':")
        skapa_losenord(test_losenord)
    except AssertionError as fel:
        print(f"Fel: {fel}\n")