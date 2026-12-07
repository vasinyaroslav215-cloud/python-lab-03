word = input("Введите слово:")
reversed_word = word[::-1]
if word == reversed_word:
    print("Ваше слово является палиндромом")
else:
    print("Ваше слово не является палиндромом")