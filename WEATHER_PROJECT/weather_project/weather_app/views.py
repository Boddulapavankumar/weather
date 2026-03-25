from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):

    city = request.POST.get('city', 'indore')

    # -------- Weather API --------
    weather_url = 'https://api.openweathermap.org/data/2.5/weather'
    weather_params = {
        'q': city,
        'appid': 'e8fc235f9d3ca8170a2f6d08def9ebe6',  # Your OpenWeather API key
        'units': 'metric'
    }

    # -------- Google Image API --------
    GOOGLE_API_KEY = 'AIzaSyDzIDEPpB0Kfxk3CWwsTh58eVfl6AhLXgg'  # Your Google API key
    SEARCH_ENGINE_ID = '26cd83dd9c4724988'                       # Your Search Engine ID

    image_url = None

    try:
        query = f"{city} 1920x1080"
        city_url = (
            f"https://www.googleapis.com/customsearch/v1"
            f"?key={GOOGLE_API_KEY}"
            f"&cx={SEARCH_ENGINE_ID}"
            f"&q={query}"
            f"&searchType=image"
            f"&imgSize=xlarge"
        )

        image_response = requests.get(city_url, timeout=5).json()
        search_items = image_response.get("items")

        if search_items and len(search_items) > 0:   # <-- safer now
            image_url = search_items[0].get('link')

    except Exception:
        image_url = None  # fallback if Google API fails

    # -------- Weather Data --------
    try:
        data = requests.get(weather_url, params=weather_params, timeout=5).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'image_url': image_url,
            'exception_occurred': False
        })

    except KeyError:
        messages.error(request, 'Entered city is not available')
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': day,
            'city': 'indore',
            'image_url': None,
            'exception_occurred': True
        })
