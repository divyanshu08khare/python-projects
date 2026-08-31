season_work = {
    "Sunny": "Go for a walk",
    "Rainy":  "Read a book",
    "Snowy": "Build a snowman"
}

def take_weather_update():
    weather_status = input("How's the weather?\n").capitalize()
    return weather_status

weather = take_weather_update()
print(f"you must {season_work[weather]} in this {weather} weather")