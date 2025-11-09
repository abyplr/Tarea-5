#Se solicita un número mayor que 100
num = int(input('Ingrese un número mayor que 100: '))
#Bucle para asegurar que el número sea mayor que 100
while num < 100:
    print("Error en el número")
    num= int(input('Ingrese un número mayor que 100: '))
ultimo = num % 10 #Se obtiene el último dígito del número
#si el último dígito es 4, 7 o 9, se verifica si es divisible por 3
if ultimo== 4 or ultimo==7 or ultimo==9:
    if num%3==0:
        print('Es divisible por 3')
    else: 
        print('No es divisible por 3')
#si el último dígito es 1 o 5, se imprime el número sin el último dígito
elif ultimo==1 or ultimo==5:
    print(num//10)
#en caso contrario, se imprime el residuo de la división entre 3
else:
    print(num%3)

