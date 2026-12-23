# los sets son muy parecidos a los diccionarios/tuplas y listas solo que con la diferencia de que no siguen un orden por lo que no puedes acceder de la forma que se hace con listas y dicts y no aceptan valores duplicados

mi_set = {1,2,3,4,5,6,7,8,9,10}

# en caso de que quieres definir un set vacio se hace de la siguiente forma:
set()

# añadiendo elementos
mi_set.add(11)
mi_set.add(5) # no se añadio por que ya estaba en el set
print(mi_set)

# quitando elementos
mi_set.remove(4) # remove() elimina el parametro que tu le das si esque esta en el set de lo contrario lanzara un error
mi_set.discard(4) # a diferencia del anterior este no te avisara si el elemento no esta

# clear() limpia un set
# mi_set.clear()
# print(mi_set)

# issubset() verifica si sus elemenetos estan dentro de un set mas grande, mientras que issuperset() verifica si sus elementos estan dentro de un set mas pequeños

a = {1,2,3}
b = {1,2,3,4,5}

print(a.issubset(b)) # True
print(b.issuperset(a))

# isdisjoint() verifica si los sets no tienen nungun elemento en comun
print(a.isdisjoint(b)) # False

# operadores de set's

# 1 - '|'  devuelve un nuevo set con los elementos de ambos sets
new1 = {2,4,6,7,8}
new2 = {1,3,5,7,8}
print(new1 | new2)

# 2 - '&' devuelve un nuevo set con los elementos que los sets tienen en comun
print(new1 & new2)

# 3 - '-' devuelve un nuevo set con los elementos del primer set que no estan en otros sets
print(new1 - new2)

# 4 - '^' lo mismo pero devuelve los numeros que no tienen en comun
print(new1 ^ new2)

# por supuesto los sets tambien tiene operadores de asignacio, '|= &= -= ^='

# por ejemplo '-=' encuentra las difrenecias entre ambos y actuaiza el primer set
new1 -= new2
print(new1)

# otras verificaciones
print(2 in new1) # True