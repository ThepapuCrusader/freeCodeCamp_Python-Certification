# Tuplas: al igual que las listas son secuencias ordenadas de elementos pero a diferencia de etas ultimas las tuplas son inmutables

my_tuple = (1, 2, 3, 4) # lo que da origen a las tuplas son las ',' los parentesis son opcionales
my_tuple2 = 5, 6, 7, 8 # tupla

print(my_tuple2)

# tuplas de un solo valor
single_value_tuple = ('A',)

# Como dije anteriormente las tuplas son inmutables por lo que no se pueden alterar solo accesar
print(my_tuple[0]) # 1
print(my_tuple[-1]) # 4

# tuple(), mismo tipo de funcion que list()
my_string = 'Avanti Savoia'
my_new_tuple = tuple(my_string)
print(my_new_tuple)

# Verificando si un elemento se encuentra en una tupla
print(5 in my_tuple2)
print('Avanti' in my_string)

# Desempaquetando valores de una tupla (mismo procedimiento que con una lista)
mi_novedosa_tupla = ('Nombre', 24, 'Localidad')
nombre, edad, localidad = mi_novedosa_tupla
print(nombre)
print(edad)
print(localidad)

# lo mismo pero almacenando la mayor parte de la informacion en una sola variable
nombre, *todo_lo_demas = mi_novedosa_tupla
print(nombre)
print(todo_lo_demas)

# hay una forma mas simple de hacer todo lo anterior (la creacion de una tupla y la asignacion a variables):
cosa1, cosa2 = 'ABC', 291379012
print(cosa1)
print(cosa2)

# al python evaluar primero las variables de la derecha antes de asignarlas a sus valores de la izquierda, lo que nos permite invertirlas
cosa2, cosa1 = cosa1, cosa2
print(cosa1)
print(cosa2)

# una funcion puede retornar una tupla al separar variables o valores mediante una coma en una declaracion 'return'
def my_func():
    value1 = 10
    value2 = 20
    return value1, value2 # esto es una tupla ya que es equivalente a (v1, v2)

tuple_func = my_func()
print(tuple_func) # por supuesto tambien se puede desempaquetar en multiples variables

num1, num2 = my_func()
print(num1)
print(num2)

#Slicing
tuple_for_slicing = 'ABC', 'DEF', 'GHI', 'JKL' 'MNÑ'
print(tuple_for_slicing[1:3])

# Comparando tuplas: python ejecuta esto comparando valores correspondientes de izquierada con derecha es decir el primero con el primero del otro y asi
print((2,3)>(1,4)) # True
# Con que la primera pareja de como resultado True python cerrara la comparacion
print((1,2)<(1,2,3)) # True, aunque los elementos a comparar son iguales la primera tupla es mas pequeña por lo que devuelve True
print((1,2)==(1,2)) # Son iguales

# Eliminando valores de una tupla
# No puedes, con inmutables