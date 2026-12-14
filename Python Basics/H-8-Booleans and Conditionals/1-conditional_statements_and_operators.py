# Condicionales: te permiten controlar el como se comporta tu programa basado en condiciones especificas que pueden ser 'True' o 'False'

# Operadores de Comparacion:
# '==': compara si dos valores son iguales
# '!=': compara si 2 valores son disitntos
# '>': compara si el valor de la izquierda es mayor que el valor de la derecha
# '<': compara si el valor de la derecha es superior al de la izquierda
# '>=': compara si el valor izquierdo es mayor o igual que el valor derecho
# '<=': compara si el valor izquierdo es menor o igual al valor derecho

print(4 == 4) # True
print(2 == 4) # False
print(2 != 5) # True
print(10 > 1) # True
print(2 < 100) # True
print(4 > 10) # False
print(10 >= 10) # True
print(8 <= 10) # True

# Estos operadores por si solos no son muy efectivos, pero si los empleamos junto con los llamados 'coondicionales' la cosa cambia:

if condition:
    pass # 'pass' no hace nada
# 'if condition:', es el condicional mas basico que hay ya que en solo si se cumple la condicion impuesta al lado del if se ejecutara el bloque de codigo que esta dentro de la declaracion 'if'
# PD: los 4 espacios antes del 'pass' (en este caso) es la indentacion, esto define el codigo perteneciente a la declaracion condicional

age = 21 

if (age > 18):
    print('Puedes votar') 

# else: dentro de un 'if' puedes agregar otra clausula llamada 'else' que es el codigo que se ejecutara si no se cumple la primera condicicion
newage = 12
if (newage > 18):
    print('Puedes votar')
else:
    print('No puedes votar')


# elif: condicionales extra ademas del 'if', uso recurrente cuando quieres verificar multiples condiciones
 
if (age > 18):
    print('Puedes votar')
elif (age >= 15):
    print('Aun no puedes votar sin embargo ya puedes empezar a trabajar')
else:
    print('Eres un niño')
