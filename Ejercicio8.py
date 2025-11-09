#Se solicita al usuario el número de términos que quiere conocer
n = int(input("Ingrese el número de términos de la serie de Fibonacci que quiere conocer: "))
#Se define la función recursiva para calcular los términos 
def fibonacci (n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
print("Los primeros", n, "términos de la secuencia de Fibonacci son:")
#Se muestra en pantalla la serie de Fibonacci hasta el término deseado
for i in range(n):
    print(fibonacci(i), end=", ")
