parol = input("Parol kiriting: ")
natija = ("Parol talabga javob bermaydi", "Parol qabul qilindi")
print(natija[len(parol) >= 6 and not parol.isdigit()])

