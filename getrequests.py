import requests

# api-endpoint
URL = "https://api.openweathermap.org/data/2.5/weather?lat=35.79&lon=78.78&appid=c0a6ffe8e65acc010427ae6f2952094f"

# location given here
location = "delhi technological university"

# defining a params dict for the parameters to be sent to the API
#PARAMS = {'address':location}

# sending get request and saving the response as response object
r = requests.get(url = URL)

# extracting data in json format
data = r.json()

print(data)

# extracting latitude, longitude and formatted address
# of the first matching location
#latitude = data['results'][0]['geometry']['location']['lat']
#longitude = data['results'][0]['geometry'Python: Select Interpreter]['location']['lng']
#formatted_address = data['results'][0]['formatted_address']

# printing the output
#print("Latitude:%s\nLongitude:%s\nFormatted Address:%s"
#    %(latitude, longitude,formatted_address))
