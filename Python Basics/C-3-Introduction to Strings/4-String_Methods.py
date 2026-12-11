# Antes que nada definamos un metodo, es una funcion a la que llamas mediante un valor, con esto dicho veamos que metodos tien python para los strigns

my_new_str = 'Heil Preußen'

# 1 - upper(): devuelve un nuevo string con sus caracteres en mayusculas
my_upper_var = upper(my_new_str)
print(my_upper_var) # HEIL PREUßEN

# 2 - lower(): similar a upeer solo que devuelve la cadena en minusculas
my_lower_var = lower(my_new_str)
print(my_lower_var) # heil preußen

# 3 - strip(): remueve los espacios en blanco al inicio y al final del string
my_str = '    ABCDE    '
my_trimmed_var = strip(my_str)
print(my_trimmed_var) # ABCDE

# 4 - replace(): el proposito de este metodo es el de reemplazar caracteres especificos dentro de una cadena
my_str2 = 'Hola World'
my_new_str2 = my_str2.replace('Hola', 'Hello') # El primer argumento que recibe el metodo es la cadena a buscar dentro del string y el segundo su reemplazo
print(my_new_str2) # Hello World

# 5 - split(): separa los caracteres de un string mediante un separador especificado en el metodo y los guarda en una lista, si al metodo no se le es dado ningun argumento tomara los espacios en blanco como separadores
my_split_var = my_str2.split()
print(my_split_var) # ['Hola','World']

# 6 - join(): DE forma similar al anterior este metodo separa elementos de una lista en un string cpn un separador que se especifica al invocarlo
my_list = ['A', 'B', 'C']
my_new_string = ' '.join(my_list) # La cadena con un espacio es el separador
print(my_new_string) # 'A B C'

# 7 - startswith() y endswith(): ambos son funcionan de la misma manera el primero verifica si un string comienza con el argumento que le pasaste (en cuyo caso devuelve 'True') y el otro hace lo mismo pero con el final del string
my_new_str3 = 'La pizza con piña es un crimen contra la gastronomia'
print(my_new_str3.startswith('La')) # True
print(my_new_str3.endswith('mia')) # True

# 8 - find(): a esta funcion le das un argumento que es el o los caracteres a buscar dentro de un string, si los encuentra devuelve su posicion exacta indexada, si no lo hace devuelve '-1'
my_new_str4 = 'Toc toc on frappe a ma porte'
print(my_new_str4.find('toc')) # 4

# 9 - count(): cuenta cuantas veces se repite en un string el argumento que tu le das
print(my_new_str4.count('o')) # 4

# 10 - capitalize(): Convierte a mayuscula la primera letra de un string mientras los demas permanecen en minusculas
my_noncapitalaze_string = 'bon dia'
my_capitalized_string = my_noncapitalaze_string.capitalize()
print(my_capitalized_string) # Bon dia

# 11 - isupper(): devuelve 'True' si TODOS los caracteres estan en mayusculas de otra forma devuelve 'False'. islower() funciona de la misma forma pero con minusculas
my_upper_str = 'ABC'
mi_first_letter_upper = 'Abc'
my_lower_str = 'abc'
print(my_upper_str.isupper()) # devuelve True
prin(my_first_letter_upper.isupper()) # devuelve False
print(ny_lower_str.islower()) # devuelve True
print(mi_first_letter_upper.islower()) #devuelve False

# 12 - title(): devuelve un string con todos sus letras iniciales en mayusculas
my_str10 = 'comida rapida'
print(my_str10.title()) # Comida Rapida
