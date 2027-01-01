# para debuggear de una manera mas interactiva y facil tenemos el modulo pdb de python
import pdb

def divide_func(a, b):
    pdb.set_trace() # con el uso de esta funcion inspeccionamos paso a paso el codigo, las variables y el funcionamiento del programa
    return a / b

print(divide_func(12,3))
# al ejecutar el codigo, veremos una linea que indica la ubicacion del archivo y la linea donde llamaste a la funcion 'set_trace()'
# abajo de ella, hay prompt interactivo de pdb, si escribes 'help' veras todos los comandos de pdb a tu disposicion

# por ejemplo si quieres inspeccionar un variable esscribes 'whatis' (en el prompt) seguido del nombre de la variable
# para continuar con el flujo se programa escribe 'continue', 'cont' o 'c'