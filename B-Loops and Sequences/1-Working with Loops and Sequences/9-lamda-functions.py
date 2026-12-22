# funciones anonimas de una sola linea osea 'lambda'
#por ejemplo
lambda num: num ** 2 # esta funcion recibe un 'num' y lo eleva al cudadrado
# son muy usadas a la hora de combinarse con otras funciones como map() y filter()
numbers = [1, 2, 3, 4, 5]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers)) # lambda recibe un numero y verifica si es divisible por 2
print(even_numbers)  # [2, 4]
# lo anterior es equivalente a esto
def example_func(number):
    if number % 2 == 0:
        return number

even_numbers = list(filter(example_func, numbers))
print(even_numbers)
# obviamente hay que tener en cuenta ciertas cosas respecto a las funciones anonimas
# 1 - No asignarlas a variables ya que dejaria de er una funcion anonima (contraria a su proposito)
# 2 - Evitar crear funciones lambda complejas, para esos casos es mejor usar una funcion regular