#una linea
"""
precionar 3 veces la tecla shif + la tecla doble comillas 
"""
numerico = 8 # enteros
precio = 22.20 # flotantes
nombre = "Hola"
flag = True # True / False tipo de dato booleanos 

def ventas(producto, precio) :
    iva = 1.15
    total_pagar = precio * iva
    return total_pagar

producto = "Coca-Cola"


mensaje = ventas(producto,25.30)

#print(mensaje)

print("total a pagar por el producto: ", producto," ",ventas(producto,25.30))
#print("total a pagar por el producto: ", producto," ")




