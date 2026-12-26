raqam = input("Telefon raqamini kiriting: ")
natija = ("Telefon raqami noto'g'ri", "Telefon raqami to'g'ri")
print(natija[raqam.startswith("+998") and raqam[4:].isdigit()])

