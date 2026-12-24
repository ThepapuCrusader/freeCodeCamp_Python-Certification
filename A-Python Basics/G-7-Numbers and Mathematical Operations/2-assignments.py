# Asignacion de variables pero con numeros

my_var = 10
my_var += 5
print(my_var) # 15

my_var2 = 20
my_var2 = my_var2 = 10
print(my_var2)

# Pese a que ambas operaciones resultan en lo mismo, es mucho mas optimo emplear la primera ya que minimiza las redundancias y potenciales errores que pueden aparecer sumado a que es mas legible

# El mismo principio es aplicable para ortras operaciones

my_subs_var = 10
my_subs_var -= 5
print(my_subs_var) # 5

my_mult_var = 4
my_mult_var *= 5
print(my_mult_var) # 20

my_div_var = 30
my_div_var /= 5
print(my_div_var) # 6

my_fldiv_var = 20
my_fldiv_var //= 6
print(my_fldiv_var) # 2

my_mod_var = 12
my_mod_var %= 5
print(my_mod_var) # 2

my_exp_var = 2
my_exp_var **= 5
print(my_exp_var) # 32