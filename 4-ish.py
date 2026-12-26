login = input("Login kiriting: ")
natija = ("Login noto'g'ri", "Login qabul qilindi")
print(natija[login.isalnum() and len(login) >= 5])

