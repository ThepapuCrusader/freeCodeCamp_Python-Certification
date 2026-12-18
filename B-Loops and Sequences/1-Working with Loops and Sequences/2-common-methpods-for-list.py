# Metodos comunes pero utiles en el manejo de listas

nueva_lista = [1,2,3,4,5]

# append(), como el nombre sugiere con este metodo añadimos un nuevo elemento (ints, strs, lo que sea) al final de la lista
nueva_lista.append(6)
print(nueva_lista)

# extend(), a diferencia de el primero este metodo te permite ingresar varios elementos al final de una lista, al añadir los elementos de otra lista ya existente
new_elements = [7,8,9,10]
nueva_lista.extend(new_elements)
print(nueva_lista)

# insert(), este metodo recibe 2 argumentos, el primero es la poscion en la que queremos añadir un nuevo elemento mientras ue el segundo es ele nuevo elemento a añadir
# este metodo no reemplaza lo que sea que este en la posicion especificada simplemente añade uno nuevo en dicha posicion sin eliminar el anterior
nueva_lista.insert(1, 'A')
print(nueva_lista)

# remove(), este metodo recibe un agrumento el cual es el elemento a eliminar, solo remueve la primera aparicion de cicho elemento si existen mas los dejara intactos
nueva_lista.remove('A')
print(nueva_lista)

# pop(), elimina un elemento espcecifico de una lista mediante su posicion, si no se le es dada dicha posicion por defecto eliminara el ultimo elemento de la lista
nueva_lista.pop(8) # elemento en la posicion 8
print(nueva_lista)

# clear(), vacia al completo una lista
nueva_lista.clear() # []
print(nueva_lista)

# sort(), ordena ascendentemente (por defecto) una lista 
ultima_lista = [9,23,2,6,5.5,6,7,8,9]
ultima_lista.sort()
print(ultima_lista)

# sorted(), este ultimo crea una nueva lista en lugar de modifcar la ya existente
sorted_list = sorted(ultima_lista)
print(sorted_list)

# reverse(), invierte el orden de los elementos de una lista,
ultima_lista.reverse()
print(ultima_lista)

# index(), devuelve el indice de un elemento en concreto
print(ultima_lista.index(2))