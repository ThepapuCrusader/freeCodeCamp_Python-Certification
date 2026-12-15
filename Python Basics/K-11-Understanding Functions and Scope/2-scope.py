descuento = 0.10

def calc_precio_final(precio):
    precio_total = precio - precio*descuento
    return precio_total 

# Aunque no lo parezca lo siguiente es muy |importante: las variables creadas dentro de una funcion solo existen dentro de esto por lo que soin inaccesibles desde afuera
# 'descuento' si es accesible ya que es una variable global en cambio 'precio_total no'
# y por ultimo si al argumento que le pasas a una funcion le cambias el valor dentro de esta, el valor que tu ingresaste permanece