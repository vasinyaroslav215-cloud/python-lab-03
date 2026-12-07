word = input("Введите слово:")
index_o = word.find('о')
if index_o != -1:
    result1 = word[:index_o] + word[index_o + 1:]
else:
    result1 = word

index_l = word.rfind('л')
if index_l != -1:
    result2 = word[:index_l] + word[index_l + 1:]
else:
    result2 = word
print(f"Исходное слово: {word}")
print(f"Слово без первой 'о': {result1}")
print(f"Слово без последней 'л': {result2}")