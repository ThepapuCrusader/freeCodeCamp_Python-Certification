# Resumen

my_NEW_tuple = 12, 'AA', False, 0.2, [1,2,3,4], (1,2)

# count(), al igual que con los strings este metodo es usado para determinar cuantas veces aparece un elemento dentro de una tupla
print(my_NEW_tuple.count(12)) # 1
# Si el elemento a contar no existe dentro de la tupla el metodo devolvera 0
print(my_NEW_tuple.count('B')) # 0

# index(), devuelve la posicion indexada de un elemento en concreto
print(my_NEW_tuple.index(False)) # 2
# tambien podemos pasarle argumentos (opcionales) de inicio y de fin
print(my_NEW_tuple.index(0.2, 1, 5)) # empezara a buscar desde el primer indice hasta antes del quinto

# sorted(), exactamente lo mismo que con las listas solo que al usarlas en una tupla crea una nueva lista con los elementos de dicha tupla
print(sorted(my_NEW_tuple))
# por supuesto esto no solo se queda ahi, podemos cambiar el comprtamiento de sorted() mediante 2 agrumentos opcionales: 'key' y 'reverse'
print(sorted(my_NEW_tuple, key=len)) # ordena la nueva lista por la longitud de sus elementos
print(sorted(my_NEW_tuple, reverse=True)) # invierte la lista