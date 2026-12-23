# el caso de hoy son: las formas mas convenientes de iterar sobre un diccionario

mis_pelotas = {
    'parasito1': 'Instagram',
    'parasito2': 'Reddit',
    'parasito3': 'Twitter/X',
    'parasito4': 'Discord'
}

# si quieres obtener solo los valoress de un diccionario 
for parasitos in mis_pelotas.values():
    print(parasitos)

# si quieres obtener solo la claves
for claves_parasitos in mis_pelotas.keys():
    print(claves_parasitos)

# y si quieres obtener todo
for claves, valores in mis_pelotas.items():
    print(claves, valores)

# que psa si por ejemplo queremos actualizar el valor de un producto en un dict
libros = {
    'Dune':18000,
    'Starship Troopers': 22800,
    'Alas de Mierda': 200
}

for libro, precio in libros.items():
    libros[libro] = round(precio*0.8) #descuento del 20%

# usando enumerate() para obtener un indice

for libro in enumerate(libros): # devuelve solo las claves
    print(libro) # devuelve un tupal con el indice y el libro

#for index,libro in enumerate(libros): # lo mismo pero asginamos el indice auna variable de bucle
    #print(index, libro)

for precios in enumerate(libros.values()): 
    print(precios)

# y por ultimo con todos los datos del diccionario
for libro in enumerate(libros.items()):
    print(libro)

for indice, libro in enumerate(libros.items(), 1): # con variable de indice y conteo personalizado
    print(indice, libro)