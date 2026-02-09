from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def index():
    """Página principal con el formulario de búsqueda"""
    return render_template('index.html')

@app.route('/map', methods=['POST'])
def map_view():
    """Procesa la búsqueda y muestra el mapa"""
    # Obtener el lugar ingresado por el usuario
    place = request.form.get('place')
    
    # Configurar la petición a la API de Nominatim
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        'q': place,
        'format': 'json',
        'limit': 1
    }
    headers = {
        'User-Agent': 'FlaskGeoApp/1.0 (Educational Project)'
    }
    
    # Realizar la petición a la API
    response = requests.get(url, params=params, headers=headers)
    data = response.json()
    
    # Verificar si se encontraron resultados
    if data:
        location = data[0]
        lat = location['lat']
        lon = location['lon']
        display_name = location['display_name']
        
        return render_template('map.html', 
                             lat=lat, 
                             lon=lon, 
                             place=display_name)
    else:
        # Si no se encontró el lugar
        return render_template('index.html', 
                             error="No se encontró el lugar. Intenta de nuevo.")

if __name__ == '__main__':
    app.run(debug=True)