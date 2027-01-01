# Al escribir codigo en python es normal cometer errores cuando esto sucede python nos avisa con determinados mensajes para variadas situaciones
# Estos mensajes son los siguienes

# 'SyntaxError', error de sintaxis
print('SDAKLNDAOK' # por ejemplo aqui, olvide cerra un parentesis

# 'NameError', ejecutar una operacion en una variable mal escrita o que no existe
print(name)

# 'TypeError', ejecutar una operacion con tipos de dato incomaptibles
5 + 'aaaaa'

# 'IndexError', acceder a un indice de una lista (o lo que sea) que esta fuera de los limites de la longitud de la lista
mi_lista = [1,2,3]
pprint(mi_lista[5])

# 'AttributeError', usar un metodo que no corresponde a un objeto
n = 12
n.append(2)
