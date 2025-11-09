#solicia al usuario un número entero
num = int(input("Ingrese un número entero:"))
#bucle para asegurar que el número sea mayor a 1
while num<=1:
    print("Error en el Número")
    num = int(input("Ingrese un número entero:"))
    if num>1:
        break
num_primo=True #se asume que el número es primo
#bucle para verificar si el número es primo (que sus unicos divisores sean 1 y él mismo)
#range termina en la raíz cuadrada del número porque si un número tiene un divisor mayor que su raíz cuadrada, el otro divisor debe ser menor que la raíz cuadrada
for i in range(2, int(num**0.5)+1):
    if num%i==0:
        num_primo=False
        break
#se imprime el resultado
if (num%num == 0) and (num_primo==False):
    print("False. No es un número primo")
else:
    print("True. Es un número primo")