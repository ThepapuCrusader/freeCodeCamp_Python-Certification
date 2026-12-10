# Al trabajar con strings habra momentos donde necesites combinar varios tipos de elementos distintos 

# 1 - Concatenacion
str1 = 'Primera'
str2 = 'frase'

combined_str = str1 + ' ' + str2 # Concatenacion es el arte de combinar varios trings en un solo lugar, para ellos se emplea el simbolo "+". PD: las comillas simples vacias que se encuentran entre medio son para darle espacio a las variables conactenadas de otro modo quedarian pegadas las unas a las otras
print(combined_str) # Devolvera: 'Primera frase'

# Algo muy importante a recordar es que la concatenacion solo funciona con datos de tipo string, si lo intentas con un integer, float, etc te resultara en un error
# Para evitar esto, lo que hay que hacer es convertir ese dato distinto en un string
nombre = 'Pedro'
edad = 12 
name_and_age = nombre + ' ' + str(edad) # con esta funcion convertimos el integer en un string, si omites este metodo python lanzara un error de tipos
print(name_and_age) # Devolvera: 'Pedro 12'

# Otra opcion para concatenar es usando el simoblo '+=' el cual permite la conactenacion y la asignacion

nombre2 = 'Otto '
edad2 = 71
name_nand_age = nombre2 # Valor actual: 'Otto '
name_and_age += str(edad2) # Nuevo valor: 'Otto 71'

# 2 - Repetion
# Si quieres repetir un texto varias veces lo que debes hacer es multiplicar ese texto (usando el simbolo "*") por la cantida de veces requerida 

var1 = 'a'
repeated_var = var1 * 4
print(var1) # Devolvera: 'aaaa'

# Un equivalente de lo de arriba es '*=' 
var2 = 'b'
var2 *= 3
print(var2) # Devolvera: 'bbb'

# Interpolacion
# En Python hay una variante de strings llamada como 'f-strings' (formatted string literals) cuya principal funcion es combinar variables u expresiones dentro de un string usando '{}' para insertar dichos valores
randomNumber = 32
randomText = 'Marzo'
new_string = f'Faltan {randomNumber} dias para {randomText}' # los 'f-strings' siempre comienzan con una 'f' o 'F' antes de las comillas
print(new_string) # Devolvera: 'Flatan 32 dias para Marzo' 
