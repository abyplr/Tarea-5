import math
#Se solicitan las coordenadas de dos puntos al usuario
coord1 = input("Ingrese las coordenadas del punto 1: ")
coord2 = input("Ingrese las coordenadas del punto 2: ")
# Se eliminan paréntesis y espacios
coord1 = coord1.replace("(", "").replace(")", "").strip()
coord2 = coord2.replace("(", "").replace(")", "").strip()   
# Se convierten a listas de float 
c1 = list(map(float, coord1.split(",")))
c2 = list(map(float, coord2.split(",")))
# Se calcula la distancia usando la fórmula del haversine
R = 6378.1
lat1 = (c1[0]) * (math.pi / 180)
lon1 = (c1[1]) * (math.pi / 180)
lat2 = (c2[0]) * (math.pi / 180)
lon2 = (c2[1]) * (math.pi / 180)
haversin1 = math.sin((lat2 - lat1) / 2)**2
haversin2 = math.sin((lon2 - lon1) / 2)**2
d = 2 * R * math.asin(math.sqrt(haversin1 + (math.cos(lat1) * math.cos(lat2) * haversin2)))
# Se imprime la distancia con tres decimales
print(f"La distancia entre los dos puntos es de: {d:.3f} km")

# Ejemplos de coordenadas para probar la distancia respecto a CDMX:
#1.- CDMX: (19.4326, -99.1332) y Nueva York: (40.7128, -74.0060)
#distancia ≈ 3360 km
#2.- CDMX: (19.4326, -99.1332) y París: (48.8566, 2.3522)
#distancia ≈ 9200 km
#3.- CDMX: (19.4326, -99.1332) y Tokio: (35.6895, 139.6917)
#distancia ≈ 11300 km