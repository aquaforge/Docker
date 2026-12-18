import random
import string

PASSWORD_LENGTH = 12
PASSWORDS_COUNT = 5

# Набор символов: латинские буквы в разных регистрах и цифры (без подчёркивания)
characters = string.ascii_letters + string.digits

# Генерация разных паролей
passwords = set()
while len(passwords) < PASSWORDS_COUNT:
    # Подчёркивание ставим на случайную позицию, кроме первой и последней
    underscore_pos = random.randint(1, PASSWORD_LENGTH - 2)
    # Генерируем остальные символы
    chars = [random.choice(characters) for _ in range(PASSWORD_LENGTH - 1)]
    # Вставляем подчёркивание на нужную позицию
    chars.insert(underscore_pos, "_")
    password = "".join(chars)
    passwords.add(password)

# Вывод паролей через перевод строки
print("\n".join(passwords))