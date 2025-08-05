import json
import requests


def getdata(urlstr):
    res = requests.get(urlstr)
    response = json.loads(res.text)
    return response


urlstr = "https://api.openweathermap.org/data/2.5/weather?lat=35.77&lon=78.63&appid=c0a6ffe8e65acc010427ae6f2952094f"
res= getdata(urlstr)
print(res)

print('lat:',res['coord']['lat'])
print('lon:',res['coord']['lon'])
print('weather temp:',res['weather'][0]['main'])
print('temperature:',res[]