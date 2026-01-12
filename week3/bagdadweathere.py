weather_data={"Baghdad": {"temperature": 42, "humidity": 10, "condition": "Sunny"},
                "Cairo": {"temperature": 38, "humidity": 20, "condition": "Sunny"},
                "London": {"temperature": 15, "humidity": 70, "condition": "Cloudy"}}

city="Baghdad"
city_weather=weather_data[city]
print("wathere report")
print("City:", city)
print("Temperature:", city_weather["temperature"])
print("Humidity:", city_weather["humidity"])
print("Condition:", city_weather["condition"])
""