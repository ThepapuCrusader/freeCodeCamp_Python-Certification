# Como ver el tipo de dato de una variable
# 1 - type()
dev = 'Whoever reads this'
print(type(dev)) # Devuelve el tipo de dato de la variable, en el presente ejemplo '<class 'str'>', en otras palabras 'String'

my_integer = 10
print(type(my_integer_var))  # <class 'int'>, Integer

my_float = 4.50
print(type(my_float_var))  # <class 'float'>, Float

my_string = 'hello'
print(type(my_string_var))  # <class 'str'>, String nuevamente

my_boolean = True
print(type(my_boolean_var)) # <class 'bool'>, Boolean


# isinstance()
# Esta funcion entra en juego cuando necesites verificar el tipo de una variable antes de hacer cualquier cosa con ella.
account_balance = '12000'
# si en la variable de arriba intentas ejecutar operaciones matematicas te saltara un error, para verificar si esta variable es un integer hacemos lo siguiente
isinstance(account_balance, (int)) # el primer argumento de la funciion es la variable a preguntar, mientras que el segundo es el tipo de dato con el que quieres comparar ka variable
# Esta funcion tambien te permite verificar varios tipos a la vez
account_balance = 12000.232
isinstance(account_balance, (int, float)) # Devuelve True si cumple con al menos 1 de los argumentos provistos
