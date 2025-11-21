# Файл converter.py
# Автор: Авилов Никита Денисович
# Этот файл является частью проекта 'hello-engineer'

def converter():
    mode = input("Выберите исходную систему (dec, bin, hex): ").lower()
    number = input("Введите число для конвертации: ")
    if mode == "bin":
        try:
            dec_number = int(number, 2)
            print(f"Десятичное: {dec_number}")
            print(f"Шестнадцатеричное: {hex(dec_number)}")
        except ValueError:
            print("Ошибка: введено неверное двоичное число.")
    elif mode == "dec":
        try:
            dec_number = int(number)
            print(f"Двоичное: {bin(dec_number)}")
            print(f"Шестнадцатеричное: {hex(dec_number)}")
        except ValueError:
            print("Ошибка: введено неверное десятичное число.")
    elif mode == "hex":
        try:
            dec_number = int(number, 16)
            print(f"Двоичное: {bin(dec_number)}")
            print(f"Десятичное: {dec_number}")
        except ValueError: 
            print("Ошибка: введено неверное шестнадцатеричное число.")
    else:
        print("Ошибка: выбран неверный режим. Доступные режимы: dec, bin, hex.")

print("--- Конвертер систем счисления ---")

n = 1
while n != 0:
    converter()
    n = int(input("Продолжить программу (1) или закончить (0): "))

print("Программа завершена")