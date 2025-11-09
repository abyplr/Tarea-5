import pandas as pd
#Se solicitan al usuario dos números enteros
a = int(input('Ingrese un número entero positivo: '))
b = int(input('Ingrese otro número entero positivo: '))
#Bucle para asegurar que los números sean positivos
while a <= 0 or b <= 0:
    print("Error en los números")
    a = int(input('Ingrese un número entero positivo: '))
    b = int(input('Ingrese otro número entero positivo: '))
#Se calcula el MCD y el MCM
for i in range(1, min(a,b)+1):
    if a % i == 0 and b % i == 0:
        MCD = i
MCM = (a * b) // MCD
#Se crea un diccionario con los resultados
resultados = {
    'Número 1': a,
    'Número 2': b,
    'MCM': MCM,
    'MCD': MCD
}
#Se crea el DataFrame y se muestra en pantalla
dataframe = pd.DataFrame([resultados])
print(dataframe)
