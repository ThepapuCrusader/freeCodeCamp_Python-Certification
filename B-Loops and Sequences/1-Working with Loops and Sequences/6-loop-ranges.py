# range() se sua para generar secuencias de ints
# range(star,stop,step), el unico argumento obligatorio es 'stop' los demas son opcionales, si 'start' no se especifica por defcto es 0 

for num in range(10): 
    print(num)

for num in range(1,10): # argumento de inicio, en este caso empezara a contar desde el 1 hasta 10
    print(num)

for num in range(2,10,2): # tercer argumento 'step', define el ibcremento en cada numero, osea cuenta de dos en dos (por lo menos en este caso)
    print(num) 

# tambien range() puede ser usado para crear listas con rangos predefinidos

lista_completamente_original = list(range(0,40,4))
print(lista_completamente_original)