BASE_FARE = 50
DISTANCE_RATE = 10

def calculate_fare(distance_km):
    if distance_km < 0:
        raise ValueError("Distance cannot be negative")
    return BASE_FARE + DISTANCE_RATE * distance_km

def fares_for_trips(trips):
    fares = []
    total = 0
    for d in trips:
        fare = calculate_fare(d)
        fares.append(fare)
        total += fare
    return fares, total

if __name__ == "__main__":
    trips = [5, 10, 3]
    fares, total = fares_for_trips(trips)
    for i, fare in enumerate(fares, start=1):
        print(f"Trip {i}: ${int(fare) if fare.is_integer() else round(fare,2)}")
    print("Total Fare:", f"${int(total) if total.is_integer() else round(total,2)}")
    
