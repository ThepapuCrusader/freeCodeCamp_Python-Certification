# o boi ahora comienza lo fuerte
# Loops o ciclos son usados frecuentemente para repetir bloqies de codigo definidas por ciertas condiciones
# 1- 'for loop', generalmente usao para iterar elementos
lista = ['A','B','C','D']

for word in lista:
    print(word)
# Resultado:
#A
#B
#C
#D

# Tambien se puede usar el for loop para otros objetos iterables
for char in 'code':
    print(char)

# tambien se pueden incluir for loops dentro de otros for loops
categories = ['Fruit', 'Vegetable']
foods = ['Apple', 'Carrot', 'Banana']

for category in categories:
    for food in foods:
        print(categories, food) # el primer loop imprimira una categoria a la vez que el loop interno imprimira las 3 comidas
#Fruit Apple
#Fruit Carrot
#Fruit Banana
#Vegetable Apple
#Vegetable Carrot
#Vegetable Banana
# algo muy parecido a lo que se encuentra arriba de este comentario

# 2 - while loop, este ciclo repetira un bloque de codigo hasta que la condicion especificada en el sea falsa
numero_a_buscar = 7
intento = 0

while intento != numero_a_buscar:
    intento = int(input('Ingrese un numero del 1 al 10: '))
    if intento != numero_a_buscar:
        print('Numero equivocado intenta de nuevo')

print('Acertaste!')

# clausulas 'break' and 'continue'
# 'break' finaliza la ejecucion de un ciclo
developer_names = ['Jess', 'Naomi', 'Tom']

for developer in developer_names:
    if developer == 'Naomi':
        break # el ciclo termina cuando el 'for loop' itera sobre naomi
    print(developer)

# por otra parte 'continue' termina con la ejecucion ACTUAL de un ciclo y pasa a ala siguiente
developer_names = ['Jess', 'Naomi', 'Tom']

for developer in developer_names:
    if developer == 'Naomi':
        continue # aqui en vez de terminar el ciclo en su totalidad simplemente omite a naomi i continua su ejecucion
    print(developer)

# tambien se puede combinar un 'for loop' con un 'while loop' mediante la clausula 'else', que se ejcuta cuando el ciclo (total o iteracion) no es finalizado por una clausula 'break'

words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        print(f"'{word}' has no vowels")