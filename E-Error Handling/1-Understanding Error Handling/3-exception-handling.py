# el manejo de excepciones es el proceso de capturar y manejar errores antes de que tiren por completo tu programa
# para ello python nos ofrece 4 comandos: 'try', 'except', 'else' y 'finally'

try: # especifica el bloque donde podria ocurrir el error
    x = 10 / 0
except ZeroDivisionError: # especificacion el error esperado
    print("You can't divide by zero!") # este bloque se ejecuta si ocurre dicho error

# ejemplo con else y finally

try:
    x = 10 / 2
except ZeroDivisionError:
    print("You can't divide by zero!")
else: # se ejecuta si no ha sucedido ninguna excepcion
    print('Division successful:', x)
finally: # se ejecuta si o si haya ocurrido o no una excepcion
    print('This block always runs.')


# captura de multiples excepciones
try:
    num1 = int(input('Ingrese un numero' ))
    num2 = int(input('Ingrese un numero' ))
    result = num1 + num2
    print(result)
except ZeroDivisionError:
    print('No se puede dividir por 0')
except ValueError:
    print('Entrada invalida')

# los errores determinados en except pueden recibir un alias, util para dejar registro del error
    x = 1 / 0
except ZeroDivisionError as e:
    print(f'Error occurred: {e}')


# al igual que antes podemos especificar multiples excepciones pero esta vez en una sola linea usando tuplas
try:
    number = int(input('Enter a number: '))
    result = 10 / number
except (ValueError, ZeroDivisionError) as e:
    print(f'Error occurred: {e}')