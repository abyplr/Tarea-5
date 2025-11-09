Juan_edad = int(input ("Edad de Juan: "))
Pedro_edad = int(input("Edad de Pedro: "))
Nietos = int(input("Número de Nietos de Manuel: "))
suma = Juan_edad + Pedro_edad
#Para ver si tienen acceso a la bóveda se deben de cumplir las 3 condiciones
if (Juan_edad>=35 or Pedro_edad<=50) and (suma%2==0) and (Nietos>=1):
    print("TIENEN ACCESO A LA BÓVEDA")
#Si no se cumplen todas no tienen acceso
else:
    print("NO TIENEN ACCESO A LA BÓVEDA")

    