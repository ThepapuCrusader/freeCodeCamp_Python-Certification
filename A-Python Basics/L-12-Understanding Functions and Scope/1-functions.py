# Funciones: en palabras simples es un grupo de codigo que puedes usar las veces que consideres necesario 
# Python de por si ya trae funciones predefinidas

# Una de ellas (una de las mas importantes) es 'input()' que le permite al usuario ingresar datos
generic_data = input("Ingrese [DATO_GENERICO] ")
print('Datos recabados:', generic_data)

# Nosotros tambien podemos definir funciones de la siguiente manera:

def my_function(): # 'my_function()' es el nombre de esta funcion
    print('No pienso decirlo') # y este codigo indentado son las instrucciones de esta de funcion

# para llamar a una funcion, osea ejecutarlas hay que hacer lo siguiente:
my_function()

# Por supuesto ese no es el unico tipo de funcion que hay
# Funcion con parametros:

def calc(num1,num2): # 'num1' y 'num2' son los argumentos que recibe esta funcion, valores que tu le das la funcion para que haga con ellos lo que tu definiste en dicha funcion, PD: la funcion solo recibe 2 argumentos, no mas
    print(num1 + num2)

calc(1,2) # llamamos a la funcion y le pasamos argumentos

# argumentos posicionales
# en la funcion 'calc', 1 y 2 son argumentos posicionales, 1 = num1  y 2 = num2, si los inviertes 2 pasaria a ser num1 y 1 a num2, en esta funcion no tiene mucha relevancia ya que el resultado sera el mismo pero en otras funciones con nuevos propositos puede que si
def salute(name,age):
    print(f'Buenas tardes me llamo {name} y tengo {age} años')

salute(26, 'Papu') # en esta funcion si importa el orden y para este tipo de cosas python tiene una solucion
# esa solucion es mediante 'keywords argmuments' que consiste en lo siguiente
salute(age=26, name='Papu') # Usando esto cada dato ira a donde debe ir sin importar el orden en el que son ingresados
# tambien puedes combinar argumentos posicionales y argumentos de palabras clave en la misma funcion sin embargo el argumento posicional siempre deb ir primero de lo contrariop lanzara un error

# Funciones con valores de retorno
# Existe una palabra clave la cual es 'return' para salir de la funcion y devolver un valor, si no usas 'return' python por defecto retornara 'None'
# En la funcion 'calc' el resultado era impreso en pantalla pero no devolvia ningun valor que pudiera ser guardado por ejemplo en una variable
# y es para ello que existe 'return'

def new_calc(n1, n2):
    return n1 + n2

result = new_calc(10,10) # Ahora el resultado se puede guardar
print(result)