def pagar_colegiatura(pago, matricula) :
    tota_colegiatura = 3500.00

    if pago <= tota_colegiatura : 
        print("El monto de su pago es de: " , pago ,"\n y la colegiatura es de $: ",tota_colegiatura)
    
    return "falta pagar:", tota_colegiatura - pago
   

def beca_colegiatura(pago, matricula) :
    tota_colegiatura = 3500.00
    desc_beca = 0.80

    tota_desc = tota_colegiatura * desc_beca
    tota_pago = tota_desc - pago
    print(f"Alumno con beca, el pago fue: $ {tota_pago}")


def CalcularNota(nota, nombre) :
    if nota >= 9 :
        print("Alumno Excelente con nota de: " ,nota ,"Alumno: ",nombre)
    elif nota >= 6 and nota <= 8 :
        print("Puedes hacerlo mejor, con nota de: ", nota)
    elif nota >= 5 and nota <= 1 :
        print("Casi estas fuera con nota de: ", nota)
    elif nota == 0 :
        print("Alumno de baja")
    else :
        print("Gracias por usar el sistema")

#nota = int(input("Captura la calificacion "))
#nombre = input("Nombre del alumno: ")
#CalcularNota(nota,nombre)

mensaje = pagar_colegiatura(1500.00,"00225558")
print(mensaje)