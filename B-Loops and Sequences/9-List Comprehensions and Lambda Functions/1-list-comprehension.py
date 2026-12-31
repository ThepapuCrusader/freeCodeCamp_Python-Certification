even_numbers = []

for num in range(21):
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers) # codigo con fines explicativos
# Aunque esto es un codigo funcional y legible hay una forma mas simple de hacer lo siguiente

even_numbers = [num for num in range(41) if num % 2 == 00]
# ok, el primer 'num' es el numero que se agregara, mientras que lo demas es el mismo ciclo for del codigo explicativo (junto con su condicion)
print(even_numbers) # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]

# esta extraña forma de declarar una lista se llama 'list comprehension' cuya proposito es crear una lista en una solo linea combinando loops condiciones dentro de los corchetes
# segundo ejemplo
numbers = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers] # si el numero resulta divisible entre 2 se añadira ese numero dentro de una tupla junto a la palabra 'Even' de otra forma se lo hara con la palabra 'Odd'
# num = 7
# label = 'Even' if num % 2 == 0 else 'Odd'
print(result)

# listas internas, al trabajr con listas declare que era mas eficiente crear listas internas multiples haciendolo manualmente, sin embargo se peude mejorar la eficacia de eso al usar list-comprehesion
listas_repetidas = [[] for i in range(3)]

# filter() es usado para seleccionar dterminados iterables que cumplen con una condicion en especifico
words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

def is_long_word(word):
    return len(word) > 4

long_words = list(filter(is_long_word, words)) # el primer argumento de filter() es la funcion cuya condicion es verificar si una palabra es mayor a 4, mientras que el segundo argumento es la lista 'words', filter basicamente compara cada palabra con la condicion impuesta por la funcion ya definida
print(long_words) # ['mountain', 'river', 'cloud']

# map() similar a filter() lo que hace es aplicar una funcion previamente definida a los elementos de una lista
celsius = [0, 10, 20, 30, 40]

def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit) # [32.0, 50.0, 68.0, 86.0, 104.0]

#sum() obtine la suma de los elementos de una lista o tupla
numeros=[1,21,23,-10]
print(sum(numeros))
#tambien puedes pasarle el argumento opcional posicional 'start'
print(sum(numeros, 10))
# tambien lo puedes hacer mediante una palabra clave
print(sum(numeros, start=10)) # las dos formas dan el mismo resultado pero esta ultima es mas explicita