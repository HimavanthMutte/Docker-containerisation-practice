import requests
res = requests.get('https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true')
if res.status_code == 200:
    print(res.json()['current_weather'])