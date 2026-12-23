# las librerias son como cajas con herramientas super utiles desarrolladas por otra persona, clases, funciones y mcuhas cosas mas
# Python tiene diferentes librerias con multiples modoulos, veamos algunos de ellos
# 1- math: tiene importantes funciones relacionadas a calculos matematicos, 2- random: ideal para generacion de numeros aleatorios
# 3- re (regular expressions) expresiones regulares, 4- datetime increiblemente util para tyrabajr con fechas

# como acceder a estos modulos:
#import math # importamos el modulo, las importaciones siempre tienen que ir al principio del codigo

# si quieres llamar a una funcion de ese modulo tendras que hacerlo con el prefijo 'math'
#math.sqrt(36)

# tambien podemos darle un alias al modulo para evitar conflictos de nombre u otras cosas
#import math as mt
#mt.sqrt(36)

# en algunas ocasiones solo necesitaras importar unas cuantas funciones de  un modulo para ello existe lo siguiente
#from math import radians, trunc, floor # ahora puedes usar estas funciones sin el prefijo 'math'
#from math import radians as rd, trunc as tr, floor as fl # tamien se les puede dar alias

#radians(200)
#trunc(200.343)
#floor(3.5)

# para finalizar podemos importar todo el contenido de un modulo pero a la hora de usarlono tenemos que llamarlo mediante el prefijo de su modulo
from math import * # podemos invocar todas las funciones de math pero sin usar este uktimo como prefijo

sqrt(409)

# if __name__ = '__main__' , '__name__' es una variable de python, si un archivo de python es ejecutado directamente el valor de esta variabvle pasa a ser "__main__"
# pero si ese archivo es importado como un modulo a otro archivo el valor de '__name__' pasa a ser el nombre del archivo actual

if __name__ == "__name__": # seran muy frecuentes los encuentros con esta linea, cuyo bloque bloque de codigo solo se ejecutara si el modulo es el programa principal
    pass 