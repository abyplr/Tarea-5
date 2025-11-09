import pandas as pd
from datetime import datetime, timedelta
#Se solicita la hora en CDMX
horaing = input("Ingrese la hora de CDMX(HH:MM): ")
hora = datetime.strptime(horaing, "%H:%M")
#define una función para la diferencia horaria
def funcion(diferencia):
    return lambda base: (base + diferencia).strftime("%H:%M")
#Con la función se calcula la hora en las diferentes ciudades
Tokio = funcion(timedelta(hours=15))
Pekin = funcion(timedelta(hours=14))
Dusambe = funcion(timedelta(hours=11))
Perth = funcion(timedelta(hours=14))
Katmandu = funcion(timedelta(hours=11, minutes=45))
Vilna = funcion(timedelta(hours=8))
Freetown = funcion(timedelta(hours=6))
Rio_de_Janeiro = funcion(timedelta(hours=3))
Tegucigalpa = funcion(timedelta(hours=0))
La_Paz = funcion(timedelta(hours=-1))
#se crea un diccionario con las ciudades y sus horas 
datos = {
    'Ciudad': [
        'Tokio, Japón',
        'Pekín, China',
        'Dusambé, Tayikistán',
        'Perth, Australia',
        'Katmandú, Nepal',
        'Vilna, Lituania',
        'Freetown, Sierra Leona',
        'Río de Janeiro, Brasil',
        'Tegucigalpa, Honduras',
        'La Paz, Baja California Sur, México'
    ],
    'Hora': [
        Tokio(hora),
        Pekin(hora),
        Dusambe(hora),
        Perth(hora),
        Katmandu(hora),
        Vilna(hora),
        Freetown(hora),
        Rio_de_Janeiro(hora),
        Tegucigalpa(hora),
        La_Paz(hora)
    ]
}
#se crea el dataframe para covertirlo en tabla y se muestra en pantalla
dataframe = pd.DataFrame(datos)
print(dataframe.to_string())