# pace calculation function - as if most people don't use a running app, but whatever
def calculate_pace(distance_km, time_minutes):
    pace = time_minutes / distance_km

    minutes = int(pace)
    seconds = int((pace - minutes) * 60)

    return f"{minutes}:{seconds:02d} min/km"