# Bueno la verdad no hay mucho que decir, un "String" es una secuencia de caracteres rodeado de comillas dobles o simples

my_str = 'Hola'
my_str2 = "Hola"

# Aunque por supuesto, hay mucho mas de lo que parece a simple vista

# 1- Strings Multilinea: Un string con presencia en varias lineas

multi_string = """Linea
Multiple"""

multi_string2 = '''Contenido
Generico'''

# 2- Citas dentro de Strings, entre otras cosas relacionadas a la gramatica

# Para añdir comillas dentro de strings debes usar el opuesto, es decir si usas comillas simples debes agrupar el contenido deseado dentro de comillas dobles y viceversa
mensaje1 = "What's your house"
cita1 = 'En dicho letrero habia impreso un mensaje, "Ellos lo saben"'

# De la manera que es tipeado arriba puedes incluir comillas simples y dobles dentro de un string.
# Por el contrario si decides añadir todo con un solo tipo de comillas puedes usar el "\" 

mensaje2 = 'What\'s youtr house'
cita2 = "En dicho letrero habia impreso un mensaje, \"Ellos lo saben\""

# De esta forma no tendras problemas

# 3- Simbolos de escapes
# "\" este simbolo ('Backslash') tambien puede ser combinado con otros caracteres para dar distintos resultados
#   '\n' = Nueva linea
#   '\t' = Tabulacion
#   '\\' = Un backslash

print('Kill\nThe\nHeretic')
print('Edad:\t22')
prin('Buenas \\tardes')

# 4- Como verificar si en string tiene uno o mas caracteres en especifico
str1 = 'Tres tristes tigres'
print('Tres' in str1) # Devolvera True
print('r' in str1) # Devolvera True
print('Hola' in str1) # Devolvera False
print('d' in str1) # Devolvera False

# 5- Longitud de un string
str2 = "Longitud"
print(len(str2)) # 8

# 6- Indexar Strings, cada string tiene una posicion llamada 'index', cada secuencia comienza en la posicion 0, para acceder a estas posiciones se usan 'square brackets' o '[]'
str3 = 'Hola Mundo'
print(str3[0]) # 'H'
print(str3[2]) # 'l'

# Tambien se pueden usar de forma contraria osea indexacion negativa

print(str3[-1]) # o, devuelve el ultimo caracter
print(str3[-3]) # d, devuelve el penultimo caracter

# 7- Inmutabilidad
# Al ser Python es un lenguaje de tipado dinamico puedes reasignar valores, lo mismo sucede con los strings puedes asignarle un nuevo valor (otro string), sin embargo no puedes modificar el valor original de un string
str4 = 'H'
str4 = 'Hello' # reasignacion de valor

str4[2] = 'A' # intento de cambio de valor, esto dara un error

# PD: Los datos de tipo 'Integer', 'Float' y 'Boolean' tambien son inmutables