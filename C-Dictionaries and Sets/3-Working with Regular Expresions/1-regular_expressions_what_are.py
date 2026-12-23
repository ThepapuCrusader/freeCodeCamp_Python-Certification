# una expresion regular o 'regex' usado para verificar la coincidencia de caracteres de un texto
# comunmente usado cuando no sabes el texto exacto a buscar, ejemplos: verificar si un string comienza con determinadas letras o un nombre de usuario contiene los siguientes caracteres
# las regex te permiten buscar patrones y comprobar si una cadena coincide con ellos
# para trabajar con regex siempre se debe importar dicho modulo
import re

# en su forma mas simple un regex es un patron literal que debe aparecer atl como esta escrita, para buscar dicho patron dentro de una cadena podemos usar lafuncion 'search'
oracion = 'Hola, buenas tardes'
print(re.search('buenas', oracion)) # cuando search encuentra ese patron devuelve un objeto de ti po 'match' que contiene: 1-span: indica la posicion donde se encuentra el patron. 2-match: el texto que coincidio con el patron
# resultado = re.search('buenas', oracion)
# print(resultado.group()) ---> Equivalente a lo anterior
# print(resultado.span()) ----^

# en caso de que 'search' no encuentre nada devolvera 'None'
print(re.search('dias', oracion))

# por defecto 'search' distingue entre minusculas y mayusculas asi que 'Buenas' y 'buenas' son distintos, pero para ello hay un argumento especial
print(re,.search('Buenos', oracion, re.IGNORECASE))