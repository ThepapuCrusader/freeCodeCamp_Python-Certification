# alias y listas iguales
# 2 listas pueden contener los mismos valores y ser objetos distintos
# el asignarle un alias a una lista no crea una nueva lista, simplemente es otra forma de llamar a dicho objeto
items = ['A']
items2 = ['A']
alias = items

print(items == items2) # True
print(items is items2) # False
print(items is alias) # True

alias.append(1)
print(items)
print(alias)

# alterando listas a traves de funciones
def list_mutator(items):
    items.append('B')

list_mutator(items)
print(items)

# cabe aclarar que lo anterior es distinto a reasignar un valor ya que se usa 'append' un metodo tipico de listas

# retornando una nueva lista
def list_creator(items):
    return items + ['C']

alias = items
items = list_creator(items)
print(items)
print(alias is items)


# comparando '+' y '+='
def add_with_plus(items):
    items = items + ['B'] # Esta funcion crea una nueva lista
    return items 

def add_with_plus_equals(items):
    items += ['B'] # Esta funcion extiende la lista ya existente
    return items

print(add_with_plus(items))
print(add_with_plus_equals(items))

# Usando listas como argumento predeterminado

def list_extender(item, items=[]): # Un argumento predeterminado actua cuando el usuario o quien sea no le pasa un argmuento a la funcion en cuestion
    items.append(item) # Python crea esa lista vacia al momento de definir la funcion no al llamarla por lo que aunque invoques esta funcion multiples veces usaras la misma lista
    return items

print(list_extender('A')) 
print(list_extender('B')) 

# para evitar esto lo ideal es usar 'None'
def new_list_extender(item, items=None): 
    if items is None:
        items = [] # esta lista es creada cada vez que la funcion es llamada
    items.append(item)
    return items

print(new_list_extender('A'))
print(new_list_extender('B'))

# aunque a ambas funciones se ejecuten perfectamente sin una lista dada aun puedes pasarle una lista ya existente
new_list = [1,True,'A']
print(new_list_extender('F', new_list))

# repitiendo referencias en listas anidadas
lista_ultima = [[]] * 3 # multiplica por 3 la lista interna
print(lista_ultima) 
print(lista_ultima[0] is lista_ultima[1]) # True, al multiplicar esa lista interna, todos los objetos nacidos de esta operacion son iguales, y el referenciar a una es refernciar a todas
lista_ultima[0].append('Hello')
print(lista_ultima)
# para evitar lo anterior lo ideal es crear listas internas de forma separada
lista_ultima = [[],[],][]