# diccionarios, son aquellos que guardan colecciones de datos basados en claves y valores, cada valor esta asociado a una llave que se usa para cceder a dicho valor

diccionario = {
    'clave1': 'valor1',
    'clave2': 'valor2',
    'clave3': (22,232),
    'clave4': ['a','b']
}

# otra forma de crear un diccionario es con el metodo dict()

new_dict = dict([(1,1.0),(2,2.0),(3,3.0)])

# como acceder a un valor de un dict
print(diccionario['clave1']) #en los corchetes va el nombre de la clave del avlor que queremos buscar

# actualizar el valor
diccionario['clave1'] = 'VALOR_REEMPLAZO'
print(diccionario)

# Metodos de los DICT
# .get(), funciona casi de las misma manera que los corchetes solo que con una pequeña ventaja, devolver un valor definido por nostros en caso de que la clave que pasemos no exista
print(diccionario.get('clave1')) # clave existente

print(diccionario.get('clave6', 'No existe')) # como esa clave no existe devuelve el segundo argumento de .get()

# los metodos .keys() y .values() devuelven un objeto vista de todas las claves y valores respectivamente
print(diccionario.keys())
print(diccionario.values())

# .items() hace lo mismo que los 2 metodos anteriores combinados (incluyendo el objeto vista)
print(diccionario.items())

# .clear(), limpia el diccionario
# print(diccionario.clear())

# .pop(), elimina la clave y su valor asociado, de la misma forma que .get() le puedes pasar un segundo argumento en caso de que la clave que le pasaste no exista
diccionario.pop('clave2')
diccionario.pop('clav3', 'Esta mal escrito')
print(diccionario)

# .popitem(), elimina el utlimo elemento agregado al diccionario
# print(diccionario.popitem())

# .update(), actualiza un diccionario con los datos de otro diccionario si tienen valores iguales se sobreescriben
diccionario.update({'clave1':'valor1', 'clave5':'valor 5'})
print(diccionario)

#PD: los objetos tipo 'vista' solo muestra el contenidod e un dict sin crear una copia aparte