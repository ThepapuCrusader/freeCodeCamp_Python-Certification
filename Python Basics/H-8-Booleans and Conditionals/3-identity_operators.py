# En python las variables son objetos alamacenados en memoria, los operadores de identidad ('is', 'is not') comparan si 2 dos operandos re refieren al mismo objeto en memoria
# El operador 'is' devuelveTrue si asi lo es y False en caso contrario
# 'is not' es el opuesto de es
# 'None' representa la ausencia de un valor

respone = None # PD: False y None no son lo mismo, False es la negacion de algo mientras que None es la ausencia total de algo
print(response is None) # True
print(reponse is not None) # False

if (response is None):
  print('No hay respuesta')
else:
  print('La respuesta es', response)

# Por su puesto los operadores de identidad tambien se pueden usar con valores booleanos
respone = True
print(reponse is True) # True
print(response is not True) # False
