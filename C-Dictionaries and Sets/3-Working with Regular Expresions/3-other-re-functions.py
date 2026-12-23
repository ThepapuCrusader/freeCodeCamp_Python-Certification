import re

# match(), simjilar search pero solo busca coincidencias al incio de la funcion, si no las encuentra devuelve 'None'
print(re.match(r'\d+', '24 elefantes se balanceban'))
# <re.Match object; span=(0, 2), match='42'>
print(re.match(r'\d+', 'se balancean 24 elefantes')) # None

# si un usuario ingresa una hora (junto con otros caracteres) search y match le darian el visto bueno PERO nosotros solo queremos la hora asi que eso NO NOS SIRVE ahi es donde entra fullmatch(), esta funcion buscan entodo el string esa fecha y si encuentra esa fecha y solo esa fecha da el visto bueno

print(re.fullmatch(r'\d+:\d+', '10:30pm')) # None

print(re.fullmatch(r'\d+:\d+', '10:30'))

# cuando quieres encontrar cada coincidencia en un string es donde entra findall() que retorna una lista con ABSOLUTAMENTE todas las coincidencias
menu = 'Coffee costs 3 dollars, tea costs 2, and cake costs 5.'
print(re.findall(r'\d+', menu)) # ['3', '2', '5']

# sub() reemplaza cada coincidencia con un string de tu eleccion, ideal para ocultar passwords o una que otra cosa
message = 'My phone number is 555 0123'
print(re.sub(r'\d', '*', message))

#tambien recibe un argumento opcional que limita cuantos caracteres seran reeemplazados
print(re.sub(r'\d', '*', message, count=3))

# el otro argumento opcional es 'flags' que es basicamente cualquier condicoon que requieres imponer a la funcion
sentence = 'Cat and cat'
print(re.sub('cat', 'dog', sentence, flags=re.IGNORECASE))