# Antes que nada ¿Que es una lista?
# Una lista es un secuencia de elementos ordenados que puedentener strings, ints e incluso otras listas, al igual que los strings se ordenan en base a indexacion 0 es decir el primer elemento siempre estara en la posicion 0
# Ejemplo:
lista_generica = ['ABC', 2 , True, 0.11]

# Para accesar a un elemento de una lista se usa la anteriormente mencionada indexacion
print(lista_generica[1]) # 2
print(lista_generica[0]) # ABC
print(lista_generica[-1]) # 0.11

# Otra forma de crear una lista es usando el constructor 'list()', que convierte un elemento en una lista
elemento_generico = 'hello world'
lista = list(elemento_generico)
print(lista) # ['h', 'e', 'l', 'l', 'o', ' ', 'w', 'o', 'r', 'l', 'd']

# Para actualizar un elemento de una lista es casia de la misma forma de accesando a ella
lista_generica[0] = 'FGH'
print(lista_generica) # ['FGH', 2 , True, 0.11]

# Borrar un elemento de una lista o directamente eliminar la lista
del lista_generica[2]
print(lista_generica) # ['ABC', 2, 0.11]

del lista_generica
print(lista_generica) # lista eliminada

# Verificar si un elmento esta en una lista
new_list = [1,2,3,'KILL','THE','HERETIC']
print('KILL' in new_list) # True
print(4 in new_list) # False

# Listas dentro de otras listas
new_list3 = ['A', 2, [True, False]]
# este tipo de listas son bastante comunes y la forma de acceder a ellas no es nada compleja
new_list3[2][0] # el primer corchete especifica la posicion de la lista anidada mientras que el seguno indica el primer elemento de dicha lista

# Desempaquetando valores de una lista
new_list4 = ['Jessica', 24, 'Arrakis']
user_name, user_age, user_location = new_list4 # Cada valor de la lista se va asignando en funcion de las variables, PD: la cantidad de variables tiene que ser igual a la cantidad de valores en una lista
print(user_name, user_age, user_location)

#si quieres alamacenar un solo valor en una variable y el resto de valores en otra unica variable, puedes hacer esto
user_name, *user_info = new_list4
print(user_name, user_info)

# Slicing, no tengo que decir nada respecto a esto
comidas = ['Cazuela', 'Empanada de pino', 'Choripan', 'Pastel de choclo', 'Chorrillana']
print(comidas[1:4]) # [Empanada de pino', 'Choripan', 'Pastel de choclo']
# tambien puedes especificar intervalos
print(comidas[1::2]) # ['Empanada de pino', 'Pastel de choclo']
