#Listas de datos de sismos (fechas, zonas, magnitudes y profundidad en km)
Fechas = ["2025-03-01","2025-03-02","2025-03-03","2025-03-04","2025-03-05",
    "2025-03-06","2025-03-07","2025-03-08","2025-03-09","2025-03-10"]
Zonas = ["guerrero","oaxaca","chiapas","michoacán","guerrero",
    "oaxaca","chiapas","guerrero","oaxaca","chiapas"]
magnitudes = ["3.8","4.2","5.0","2.9","4.8","3.5","4.1","5.3","4.0","3.0"]
prof_km = [15, 80, 12, 5, 35, 120, 60, 25, 10, 90]
#Se convierte las lista de magnitudes a float
mag = list(map(float, magnitudes))
#Funcion lambda para que los Edos inicien con mayúscula
Edo_mayu = list(map(lambda s: s.capitalize(), Zonas))
#Se crea una lista de intensidad para darle etiquietas según la magnitud
intensidad = []
for m in mag:   
    if m < 3.5:
        intensidad.append("Muy Leve")
    elif 3.5 <= m < 4.5:
        intensidad.append("Leve")
    elif 4.5 <= m <= 5.5:
        intensidad.append("Moderado")
    else:
        intensidad.append("Fuerte")
#Se crea un diccionario para conocer el número de sismos por zona
conteo_por_zona = {}
for zona in Edo_mayu:  
    if zona in conteo_por_zona:
        conteo_por_zona[zona] += 1
    else:
        conteo_por_zona[zona] = 1
#Las listas se vuelve una lista de tuplas
listas = list(zip(Fechas, Edo_mayu, mag, prof_km))
#Se ordena la lista de tuplas según la magnitud en orden descendente    
listas_ordenadas = sorted(listas, key=lambda x: x[2], reverse=True)
#Se muestran los 3 sismos más grandes en pantalla
print("Los 3 sismos más grandes son:")
for i in range(3):
    fecha, estado, magnitud, prof = listas_ordenadas[i]
    print(f"{fecha} | {estado} | {magnitud} | {prof}")