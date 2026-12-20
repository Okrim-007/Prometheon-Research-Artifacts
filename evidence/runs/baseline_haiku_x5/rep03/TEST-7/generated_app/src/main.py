import json
import urllib.request
import urllib.error
from datetime import datetime

def fetch_weather_data(city: str) -> dict:
    """
    Fetch weather data from Open-Meteo API (free, no key required).
    Returns current weather for the specified city.
    """
    try:
        # Using Open-Meteo geocoding API to get coordinates
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        with urllib.request.urlopen(geo_url, timeout=5) as response:
            geo_data = json.loads(response.read().decode())
        
        if not geo_data.get('results'):
            return {'error': f'City "{city}" not found'}
        
        location = geo_data['results'][0]
        lat = location['latitude']
        lon = location['longitude']
        name = location['name']
        country = location.get('country', '')
        
        # Fetch weather data using Open-Meteo weather API
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&temperature_unit=fahrenheit"
        with urllib.request.urlopen(weather_url, timeout=5) as response:
            weather_data = json.loads(response.read().decode())
        
        current = weather_data['current']
        return {
            'city': name,
            'country': country,
            'temperature': current['temperature_2m'],
            'humidity': current['relative_humidity_2m'],
            'wind_speed': current['wind_speed_10m'],
            'weather_code': current['weather_code'],
            'timestamp': current['time']
        }
    except urllib.error.URLError as e:
        return {'error': f'Network error: {str(e)}'}
    except json.JSONDecodeError:
        return {'error': 'Failed to parse API response'}
    except Exception as e:
        return {'error': f'Unexpected error: {str(e)}'}

def get_weather_description(code: int) -> str:
    """
    Convert WMO weather code to human-readable description.
    """
    descriptions = {
        0: 'Clear sky',
        1: 'Mainly clear',
        2: 'Partly cloudy',
        3: 'Overcast',
        45: 'Foggy',
        48: 'Depositing rime fog',
        51: 'Light drizzle',
        53: 'Moderate drizzle',
        55: 'Dense drizzle',
        61: 'Slight rain',
        63: 'Moderate rain',
        65: 'Heavy rain',
        71: 'Slight snow',
        73: 'Moderate snow',
        75: 'Heavy snow',
        80: 'Slight rain showers',
        81: 'Moderate rain showers',
        82: 'Violent rain showers',
        85: 'Slight snow showers',
        86: 'Heavy snow showers',
        95: 'Thunderstorm',
        96: 'Thunderstorm with slight hail',
        99: 'Thunderstorm with heavy hail'
    }
    return descriptions.get(code, 'Unknown')

def display_weather(data: dict) -> None:
    """
    Display weather data in a formatted manner.
    """
    if 'error' in data:
        print(f"Error: {data['error']}")
        return
    
    print("\n" + "="*50)
    print(f"Weather for {data['city']}, {data['country']}")
    print("="*50)
    print(f"Temperature: {data['temperature']}°F")
    print(f"Humidity: {data['humidity']}%")
    print(f"Wind Speed: {data['wind_speed']} km/h")
    print(f"Conditions: {get_weather_description(data['weather_code'])}")
    print(f"Last Updated: {data['timestamp']}")
    print("="*50 + "\n")

def main():
    """
    Main application entry point.
    """
    print("Weather Data Fetcher")
    print("-" * 50)
    
    cities = ['New York', 'London', 'Tokyo', 'Sydney']
    
    for city in cities:
        print(f"Fetching weather for {city}...")
        weather_data = fetch_weather_data(city)
        display_weather(weather_data)

if __name__ == '__main__':
    main()
