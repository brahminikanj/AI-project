import requests
weather={'rain_chance'}
class UmbrellaAgent:
  def prec(self,latitude, longitude):
    url = 'https://api.open-meteo.com/v1/forecast'
    params = {
      "latitude": latitude,
      "longitude": longitude,
      "daily": "precipitation_probability_max",
      "timezone": "auto"
    }
    response = requests.get(url, params=params)
    res = response.json()
    rain_chance = res['daily']['precipitation_probability_max'][0]
    return rain_chance

  def think(self,rain_chance):
    if rain_chance > 50:
      return True
    else:
      return False

  def act(self,decision):
    if decision == True:
      print('Carry')
    else:
      print('dont carry')

  def run_agent(self,latitude, longitude):
    rain_perc = self.prec(latitude, longitude)
    decision = self.think(rain_perc)
    self.act(decision)

ua = UmbrellaAgent()
ua.run_agent(52.52, 10.50)