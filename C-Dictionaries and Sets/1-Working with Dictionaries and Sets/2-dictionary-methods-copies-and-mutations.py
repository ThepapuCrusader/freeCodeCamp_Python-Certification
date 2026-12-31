# para copiar un diccionarios tenemos el metodo 'copy()', si modificas algo en el diccionario original la copia no se vera afectada
my_dict = {
    'tema': 'claro'
}

my_copied_dict = my_dict.copy()

print(my_dict)
print(my_copied_dict)

# aunque este metodo crea una copia separada, los pares clave-valor del nuevo dict se siguen refiriendo a los mismos objetos del dict original
print(my_dict['tema'] is my_copied_dict['tema'])

# tambien puedes realizar una copia del mismo tipo que el anterior con el metodo dict()
my_new_copied_dict = dict(my_dict)
print(my_new_copied_dict)

# mutar un diccionario a traves de funciones, por medio de la referencia compartida (multiples variables se refieren al mismo objeto) podemos cambiar un diccionario sin la necesidad de un return

def mutator_dict(dict, theme):
    dict['tema'] = theme
    return 'Preferencias cambiadas'

print(mutator_dict(my_dict, 'Oscuro'))
print(my_dict)

# diccionario como argumento predeterminado (los diccionarios predeterminados se comportan igual que las listas predeterminadas)

def add_settings(key, value, settings={}):
    settings[key] = value
    return settings

print(add_setting('theme', 'dark')) 
print(add_setting('language', 'English'))

# es mucho mas optimo usar None, cuando se omite un diccionario

def add_settings(key, value, settings=None):
    if settings is None:
        settings = {}
    settings[key] = value
    return settings

print(add_setting('theme', 'dark')) 
print(add_setting('language', 'English'))