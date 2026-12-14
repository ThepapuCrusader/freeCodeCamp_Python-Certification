# Por supuesto tambien existen los "if anidados" que son basicamente condicionales dentro de condicionales

is_citizen = True
citizen_age = 24

if is_citizen == True:
    if (citizen_age > 18):
        print('Ya puedes votar')
    else:
        print('Aun no puedes votar')
else:
    print('Necesitas tener la ciuddadania para votar')

# Truthy and Falsy values
# En Python todo dato en terminos logicos tiene un valor booleano, aquellos que son 'True' reciben el nombre de 'Truthy' y los que no 'Falsy'