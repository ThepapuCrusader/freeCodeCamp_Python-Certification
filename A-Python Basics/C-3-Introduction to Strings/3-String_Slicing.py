# String Slicing: simple, extraer partes especificas de una cadena de texto para trabajar con ellas

my_str = 'ABCDEFGHIJKLMNÑOPQ'
print(my_str[1:3]) # Su funcionamiento es sencillo, el primer numero dentro de los corchetes es la posicion de inicio y el segundo la posicion en donde se detendra (es decir extraera los caracteres desde la posicion inicial hasta el caracter anterior al especificado en el final)
# El print superior devolvera: 'BC'

# Tambien puedes omitir el inicio o el final, en caso del inicio extraera todo hasta la segunda posicion especificada y en caso del final extraera desde la posicion especificada hasta el fin del string 
print(my_str[:8]) # Devolvera caracteres de la posicion 0 a la 7
print(my_str[8:]) # Devolvera caracteres de la posicion 8 hasta el final del string 

# Si omites ambos obtendras el string completo
print(my_str[:])

# Ademas de lo anterior existe un parametro extra 'step': "string[start:stop:step]"
print(my_str[0:17:2]) # Esto quiere decir que extraera desde la posicion 0 cada 2 caracteres hasta antes de la posicion 17

# Aprovechando lo anterior si quieres invertir una cadena de texto puedes usar lo siguiente
print(my_str[::-1]) # Devuelve: 'QPOÑNMLKJIHGFEDCBA'

# PD: todo lo anterior no modifica el string original solo crea uno nuevo
