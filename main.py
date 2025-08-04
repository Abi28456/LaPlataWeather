import requests
import csv
import os
from datetime import datetime

#Configuración API key y las coordenadas
API_KEY = '4fc02f53d9c090600d1bd5f28cce8506'
LAT = -34.9215
LON = -57.9545

#URL de la API
URL = f'https://api.openweathermap.org/data/2.5/weather?lat={LAT}&lon={LON}&appid={API_KEY}&units=metric'

response = requests.get(URL)
data = response.json()


if response.status_code == 200 and 'main' in data and 'weather' in data:
    weather_data = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'temperature': data['main']['temp'],
        'humidity': data['main']['humidity'],
        'weather': data['weather'][0]['description']
    }

    filename = 'clima-LaPlata.csv'
    file_exists = os.path.isfile(filename)

    with open(filename, 'a', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=weather_data.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(weather_data)

    print("Datos del clima en La Plata guardados correctamente.")

else:
    print("Error al obtener datos del clima")
    print("Código:", response.status_code)
    print("Respuesta:", data)

    
    
