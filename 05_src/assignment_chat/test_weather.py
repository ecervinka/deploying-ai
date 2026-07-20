# test_weather.p
from weather_service import get_weather

#import lat and long
weather = get_weather(
    43.6532,
    -79.3832
)

print(weather)