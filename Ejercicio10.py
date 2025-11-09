import numpy as np
#Listas de vectores
a = np.array([2, -1, 4])
b = np.array ([4, -2, 8])
c = np.array ([-5, 2, 1])
#Se calcula el producto escalar
ab = np.dot(a, b)
bc = np.dot(b, c)   
ca = np.dot(c, a)
#Se calcula el producto vectorial
axb = np.cross(a, b)
bxc = np.cross(b, c)
axc = np.cross(a, c)
#Se muestran en pantalla
print('El producto escalar de ab es:', ab)
print('El producto escalar de bc es:', bc)
print('El producto escalar de ca es:', ca)  
print('El producto vectorial de axb es:', axb)
print('El producto vectorial de bxc es:', bxc)   
print('El producto vectorial de axc es:', axc)
# Se define una función para realizar las operaciones con vectores ingresados por el usuario
def operaciones_vectores(v1, v2, v3):
    v1 = np.array(v1)
    v2 = np.array(v2)
    v3 = np.array(v3)
    v1v2 = np.dot(v1, v2)
    v2v3 = np.dot(v2, v3)
    v3v1 = np.dot(v3, v1)
    v1xv2 = np.cross(v1, v2)
    v2xv3 = np.cross(v2, v3)    
    v1xv3 = np.cross(v1, v3)
    print('El producto escalar de los vectores 1 y 2 es:', v1v2)   
    print('El producto escalar de los vectores 2 y 3 es:', v2v3)
    print('El producto escalar de los vectores 3 y 1 es:', v3v1)  
    print('El producto vectorial de los vectores 1 y 2 es:', v1xv2)
    print('El producto vectorial de los vectores 2 y 3 es:', v2xv3)   
    print('El producto vectorial de los vectores 1 y 3 es:', v1xv3)
    #Se verifica si los vectores son perpendiculares o paralelos
    if v1v2 == 0:
        print('Los vectores 1 y 2 son perpendiculares')
    elif v2v3 == 0:
        print('Los vectores 2 y 3 son perpendiculares')
    elif v3v1 == 0:
        print('Los vectores 3 y 1 son perpendiculares')

    if np.all(v1xv2 == 0):
        print('Los vectores 1 y 2 son paralelos')
    elif np.all(v2xv3 == 0):
        print('Los vectores 2 y 3 son paralelos')
    elif np.all(v1xv3 == 0):
        print('Los vectores 3 y 1 son paralelos')
#Se solicitan los vectores al usuario, se eliminan los corchetes (en caso de tener) y se convierten a listas de enteros
v1 = input ('Ingrese el vector 1: ')
v1 = v1.replace('[','').replace(']','')
v1 = list(map(int, v1.split(',')))
v2 = input ('Ingrese el vector 2: ')        
v2 = v2.replace('[','').replace(']','')
v2 = list(map(int, v2.split(',')))
v3 = input ('Ingrese el vector 3: ')
v3 = v3.replace('[','').replace(']','')
v3 = list(map(int, v3.split(',')))
#Se llaman a la función con los vectores ingresados por el usuario
operaciones_vectores(v1, v2, v3)

        
