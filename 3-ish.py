fayl = input("Fayl nomini kiriting: ")
natija = ("Noma'lum fayl", "Rasm fayli", "Audio fayl")
indeks = fayl.endswith(".jpg") * 1 + fayl.endswith(".mp3") * 2
print(natija[indeks])

