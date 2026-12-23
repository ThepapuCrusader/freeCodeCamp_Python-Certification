import re
# regex pueden contener secuencias especiales que inician '\':
# '\d' coincide con cualquier digito deciamel del 0 al 9
# '\w' coincide con cualquier caracter: letras, digitos y guiones bajos
# '\s' coindice con cualquier espacio en blanco, tabulacion e incluso una nueva linea
# por otra parte tambien estan las versiones mayusculas de los anteriores que hacen lo opuesto de sus versiones minusculas

# hay un peuqeño detalle con esto, Pýthon tambien utliza '\' junto algunas caracteres para ejecutar acciones especiales, para evitar conflictos es bueno siempre añadir una 'r' o 'R' al inicio de el patron regex
print(r'abc\tABC') # \t normalmente python interpreta esto como una tabulacion pero al convertir este string en un 'raw string' evitamos eso

oracion = 'Avenida 123'
print(re.search(r'\d', oracion)) # buscamos cualquier digito decimal en la oracion pero hay un problema, search solo devuelve la posicion/informacion de la primera coincidencia dejando de lado las demas
#para ello existen los llamados 'quantifiers' que especifican cuantas veces el patron en especifico se puede repetir, el ejemplo anterior solo busca un idgito

print(re.search(r'\d+', oracion))  # mientras que es busca uno o mas

# 'Quantifiers' comunes
# '*' coincide 0 o mas veces
# '?' coincide 0 o una vez (opcional)
# {n} coincide exctamente un numero de veces (n)
# {n,m} coincide desde el primer numero (n) hasta el segundo numero {m}

print(re.search(r'go*al', 'What a goooal!'))

print(re.search(r'colou?r', 'My favorite color is blue'))

print(re.search(r'\d{4}', 'Room 42, built in 1987'))

# tambien se pueden combinar quantiiers y secuencias literales
cart = 'You have 3 ITEMS in your cart.'
print(re.search(r'\d+ items', cart, re.IGNORECASE))
