#umbrella agent
weather={ 'rain_chance':80 }


class WeatherAgent:
    def prec(self, w):
        chance = w['rain_chance']
        return chance


    def think(self, chance):
        if chance>50:
            return True
        else:
            return False


    def act(self, decision):
        if decision == True:
            print("Carry Umbrella")
        else:
            print("do not carry umbrella")

    def run_agent(self, weather):
        chance = self.prec(weather)
        decision = self.think(chance)
        self.act(decision)


wa = WeatherAgent()
wa.run_agent(weather)

