# Operaciones basicas con enteros o 'integers'

my_int1 = 12
my_int2 = 2

addition_ints = my_int1 + my_int2
substraction_ints = my_int1 - my_int2
multiplication_ints = my_int1 * my_int2
division_ints = my_int1 / my_int2

# print(type(my_int1))
# print(type(my_int2)) 

# Operaciones basicas con floats o decimales

my_fl1= 8.5
my_fl2 = 2.8

addition_floats = my_fl1 + my_fl2
substraction_floats = my_fl1 - my_fl2
multiplication_floats = my_fl1 * my_fl2
division_floats = my_fl1 / my_fl2

# Mezcla: si sumas un integer con un float el resultado siempre sera de tipo 'float'
my_mixed_outcome = my_int1 + my_fl2
print(type(my_mixed_outcome))

# Operaciones matematicas mas complejas:

# MOD o '%', el resto de una division
my_new_int1 = 15
my_new_int2 = 4
mod_result = my_new_int1 % my_new_int2 # 3

# Floor division o division entera, consiste en redondear un numero al entero mas cercano
floor_int1 = 7
floor_int2 = 2
floor_outcome = floor_int1 // floor_int2 # Normalmente el resulatdo seria 3.5 pero como es division entera el resultado se redondea hacia abajo al resultado mas cercano, eneste caos a 3

#Exponentiation, elevar un numero a determinada potencia, se puede realizar tanto con integers y floats

my_new_int3 = 2
my_new_int4 = 3
exp_outcome = my_new_int3 ** my_new_int4

my_new_float1 = 12.2
my_new_float2 = 2.5
exp_outcome = my_new_float1 ** my_new_float2

# Coversion de datos

my_float_var = float(2)
my_string_var1 = float('1.231')
print(type(my_float_var))
print(type(my_string_var1))

my_integer_var = int(14.543543)
my_string_var2 = int('12')
print(type(my_integer_var))
print(type(my_string_var2))

# inf: valor mas grande que cualquier integer o float finito
infinity = float('inf')

print(infinity)  
print(type(infinity))

# Otros funciones relacionadas a ints y floats

my_round_number1 = round(8.342) # 8
my_round_number2 = round(8.342, 2) # el segundo argumento es cuantos decimales hay que tambien redondear

my_absolute_number = abs(-15) # devuelve el valor absoluto de un numero

my_last_function_number1 = pow(2,3) # si la funcion 'pow' recibe 2 argumentos es simplemente una exponenciacion
my_last_function_number2 = pow(2,3,3) # si recibe 3 argumentos, el tercero es el mod al que sera sometido el resultado de la exponenciacion de los dos primeros argumentos, en terminos simples es los siguiente: (2 ** 3) % 3 