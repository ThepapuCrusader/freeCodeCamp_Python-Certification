# en archivos anteriores mencione que al aplicar copy() a un diccionario este creaba una copia PERO ambos diccionarios seguien compartiendo objetos
# ese tipo de copias se llaman copias superficiales para crear una copia separada existe el metodo 'copy.deepcopy'

import copy

dictio = {'a': 'b', 'c': 'd', 'lista': [1,2,3,4,5,6]}
copia_superficial = dictio.copy()
copia_profunda = copy.deepcopy(dictio)

print(copia_profunda == dictio)
print(copia_superficial is dictio) # las copias superficiales aunque comparten objetos no son los mismos diccionarios
print(copia_profunda is dictio)

copia_superficial['a'] = 'C'
copia_profunda['a'] = 'B'
print(dictio)
print(copia_superficial)
print(copia_profunda)