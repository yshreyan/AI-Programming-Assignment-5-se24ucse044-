print("===================================")
print("AI BASED TRAVEL PLANNER")
print("===================================")

places = {
    "beach": {
        "place": "Goa",
        "food": "Seafood",
        "cost": 15000
    },

    "mountains": {
        "place": "Manali",
        "food": "Himachali Food",
        "cost": 12000
    },

    "history": {
        "place": "Jaipur",
        "food": "Rajasthani Thali",
        "cost": 10000
    },

    "nature": {
        "place": "Kerala",
        "food": "South Indian Food",
        "cost": 18000
    }
}

budget = int(input("Enter your budget: "))

interest = input(
    "Enter interest (beach/mountains/history/nature): "
).lower()

if interest in places:

    trip = places[interest]

    print("\nRecommended Place:", trip["place"])

    print("Recommended Food:", trip["food"])

    print("Estimated Cost:", trip["cost"])

    if budget >= trip["cost"]:
        print("Trip is within your budget")

    else:
        print("Budget is lower than estimated cost")

else:
    print("Invalid Interest")