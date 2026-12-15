# Por supuesto tambien existen los "if anidados" que son basicamente condicionales dentro de condicionales

is_citizen = True
citizen_age = 24

if is_citizen == True:
    if (citizen_age > 18):
        print('Ya puedes votar')
    else:
        print('Aun no puedes votar')
else:
    print('Necesitas tener la ciuddadania para votar')

# Truthy and Falsy values
# En Python todo dato en terminos logicos tiene un valor booleano, aquellos que son 'True' reciben el nombre de 'Truthy' y los que no 'Falsy'
# Ejemplos de valores 'Falsy':
# False, 0.0 (Float), 0 (Integer), "" (String)

# De todas formas para determinar estos valores existe el metodo 'bool()' con el que puedes transformar un dato a booleano
print(bool(0.0)) # False
print(bool("")) # False
print(bool(1.232)) # True
print(bool("as")) #True

# Operadores Booleanos u operadores logicos: cuya funcion reside en combinar multiples expresiones en condicionales

# 'and' operador que solo devuelve 'True' si ambas condiciones son verdaderas, si una de ellas es falsa devolvera 'False'
# 'and': en situaciones logicas, este operador devuelve el primer operando a comparar si este mismo es falso en caso contrario devolvera el segundo
if is_citizen and age > 18:
    print('Este codigo solo se ejecutara si ambas condiciones son verdaderas')
else:
    pass

# 'or' operador que devuelve True si al menos una de las condiciones es verdadera
# 'or' este operador devuelve el primer operando si es verdadero de otra forma devuelve el segundo
has_asthma = True
is_student = False

if has_asthma or is_student:
    print("No puedes hacer el servicio militar, Este mensaje se mostrara si una de las conciones es True")
else:
    print("Alistate")

# 'not' en palabras simples este operador invierte el valor booleano de un dato

print(not '') # True
print(not True) # False

is_admin = False

if not is_admin: # Esta liniea evalua si 'is_admin' no es True
    print("No eres administrador")
else:
    print('Bienvenido nuevamente') 
