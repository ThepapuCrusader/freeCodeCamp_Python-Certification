# Darle un formato a numeros tiene sus usos, por ejemplo al mostrar un precio a un cliente entre otros.
# Como mencione antes los precios (en algunos paises) se suelen mostrar con 2 decimales en lugar de 1 o 3 o mas
# Un f-string te permite mostrar datos de una manera mas comoda para el usuario sn cambiar el valor original

price = 12.5

print(f'El precio es: {price:.2f}') # Esta expresion muestra la variable 'price' con 2 decimales despues del punto decimal es decir '12.50'
# Como funciona: ':' inicia la especificacion del formato, '.2' especifica cuantos decimales se deben mostrar, 'f' define que es notacion float osea decimal
# Extra: usar un f-string implica la creacion de una nueva cadena que por supuesto puedes almacenar y reutilizar mas tarde
print(price)


# pese a que round() hace un trabajo similar a lo anterior, esta funcion no garantiza ceros al final
print(round(price,2)) # 12.5