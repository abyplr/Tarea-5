import ast 
#Se solicita al usuario una lista de datos
lista = input('Ingrese la lista: ')
#Se convierte el string en una lista de datos
datos = ast.literal_eval(lista)
#Se crean listas vacías para cada tipo de dato
string = []
entero = []
Bool = []
dec = []
#Se recorre los datos de la lista principal y se agregan a la lista según su tipo
for dato in datos:
    if type(dato) == bool:
        Bool.append(dato)
    elif type(dato) == int:
        entero.append(dato)
    elif type(dato) == float:
        dec.append(dato)
    elif type(dato) == str:
        string.append(dato)
#Se muestran en pantalla las listas con los datos separados por tipo
print('Datos tipo str: ', string)
print('Datos tipo int: ', entero)
print('Datos tipo bool: ', Bool)
print('Datos tipo float: ', dec)