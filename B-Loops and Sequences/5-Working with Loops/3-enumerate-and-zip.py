# si por ejemplo queremos saber el indice (o agregarlo) de los elementos de un iterable podemos hacerlo de multiples formas
elementos = ['ikshaiako', 'dsadsa', 'dasdasd', '21786r3fgev', '12']
indice = 0

for elemento in elementos:
    print(f'Indice: {indice}, Elemento: {elemento}')
    indice +=1

# pese a que lo anterior funcion hay una forma mas simple de hacer esto, que es mediante enumerate()
print(list(enumerate(elementos)))
# lo que hace este metodo es crear una un objeto 'enumerate', y mediante el metodo 'list' convertimos ese objeto en una lista, con cada elemento de la lista anterior y su indice almacenados en una tupla dentro de la nueva lista
# obviamente se le puede dar un uso mas dinamico a esto

for indice, elemento in enumerate(elementos): # guardamos en indice y elemento el contenido de las tuplas generados por el objeto enumerate
    print(f'Indice: {indice}, Elemento: {elemento}')

# pero que tal si necesitamos trabajar con multiples listas a la vez
# para ello existe la funcion zip() que combina listas en pares de elementos dentro de una tupla

elementos_serios = ['22 LR', '5.56 NATO', '.270 Winchester', '.308 Winchester']
indice=[1,2,3,4]

print(list(zip(indice, elementos_serios))) # [(1, '22 LR'), (2, '5.56 NATO'), (3, '.270 Winchester'), (4, '.308 Winchester')]

for indice, calibre in zip(indice, elementos_serios):
    print(f'indice: {indice} \tCalibre: {calibre}')