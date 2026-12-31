# tambien podemos crear nuestros propios modulos e importarlos a nuestro proyectos
# por ejemplo tenemos el archivo ejemplo.py donde hay una funcion

# def calc(a,b):
#     return a + b

# print(calc(1,2))

# para importar este modulo, escribiriamos lo siguiente

# import ejemplo.py
# y hacemos lo que necesitamos
# print(calc(3,4))

# si ejecutamos el script veremos 2 resultados, el de el modulo y el de nuestro script, eso se debe a que al importar ejemplo.py en su totalidad, tambien traemos toda la logica que este modulo ya posee

# para evitar eso tenemos un 'idiom' de python
# if __name__ == '__main__':
#     pass

# if __name__ = '__main__' , '__name__' es una variable de python, si el modulo en el que se encuentre este idiom es ejecutado directamente el valor de esta variable pasa a ser "__main__" pero si no el valor pasa a ser el nombre de ese modulo
# pero si ese archivo es importado como un modulo a otro script el valor de '__name__' pasa a ser el nombre del archivo actual
# esto es muy util, por qie supervisa que una parte del codigo solo se ejecute si el modulo es el archivo principal

# con esto podemos corregir el error del inicio

def calc(a,b):
    return a + b

if __name__ == '__main__' # solo se ejecutara si es el archivo principal
    print(calc(1,2))

import ejemplo.py

print(calc(3,4))