""" parol = input("Parol kiriting: ")

while not (not(parol[0:].isdigit() or parol[0:].isalpha()) and len(parol)>=6):
	parol = input("Xatolik! Murakkab parol kiriting: ")
print("Parol qabul qilindi!")  """




parol = input("Parol kiriting: ")
while True:
	if len(parol)<6:
		parol = input("Xatolik! Parol kamida 6 ta belgidan iborat bo'lishi kerak!: ")
		continue

	raqam = any(c.isdigit() for c in parol)
	harf = any(c.isalpha() for c in parol)
	belgi = any(not c.isalnum() for c in parol)

	if raqam and harf and belgi:
		break
	else:
		parol = input("Xatolik! Murakkab parol kiriting!: ")
print("Parol qabul qilindi!!!")


