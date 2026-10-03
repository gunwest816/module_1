name = input("Як тебе звати? ")
birth_year = input("У якому році ти народився/народилася? ")

birth_year = int(birth_year)
current_year = 2026
age = current_year - birth_year

print("Привіт,", name, "!")
print("Раді бачити тебе на курсі AI-розробник з Python.")
print("Цього року тобі виповниться", age, "років.")