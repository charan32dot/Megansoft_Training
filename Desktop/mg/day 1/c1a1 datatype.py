# PYTHON DATA TYPES 

# 1 INTEGER (int)
age = 21

print(age.bit_length())
print(age.bit_count())
print(age.to_bytes(2, byteorder="big"))


# 2. FLOAT

weight = 62.3

print(weight.is_integer())
print(weight.as_integer_ratio())
print(weight.hex())


# 3 STRING (str)


username = "travelwithcharan"
caption = "Exploring new places"

print(username.upper())
print(caption.lower())
print(caption.capitalize())
print(caption.title())
print(username.swapcase())


# 4 LIST


travel_places = ["Goa", "Manali", "Munnar"]

travel_places.append("Ooty")
print(travel_places)

travel_places.extend(["Delhi", "Mumbai"])
print(travel_places)

travel_places.insert(1, "Coorg")
print(travel_places)

travel_places.remove("Goa")
print(travel_places)

travel_places.pop()
print(travel_places)

print(travel_places.index("Munnar"))
print(travel_places.count("Delhi"))

travel_places.sort()
print(travel_places)

travel_places.reverse()
print(travel_places)

backup = travel_places.copy()
print(backup)

travel_places.clear()
print(travel_places)


# 5 SET

cricket_players = {"Rohit", "Virat", "Dhoni"}
football_players = {"Messi", "Ronaldo", "Dhoni"}

cricket_players.add("Jadeja")
print(cricket_players)

cricket_players.update(["Gill", "Bumrah"])
print(cricket_players)

cricket_players.remove("Virat")
print(cricket_players)

cricket_players.discard("Rohit")
print(cricket_players)

print(cricket_players.union(football_players))
print(cricket_players.intersection(football_players))
print(cricket_players.difference(football_players))
print(cricket_players.symmetric_difference(football_players))


backup = cricket_players.copy()
print(backup)

backup.pop()
print(backup)

backup.clear()
print(backup)


# 6 DICTIONARY

product = {
    "name": "iPhone",
    "brand": "Apple",
    "price": 75000,
    "stock": 15
}

print(product.get("name"))
print(product.keys())
print(product.values())
print(product.items())

product.update({"price": 70000})
print(product)

product.setdefault("color", "Black")
print(product)

product.pop("stock")
print(product)

product.popitem()
print(product)

backup = product.copy()
print(backup)

product.clear()
print(product)


# 7 TUPLE


flight_details = ("IndiGo", "Hyderabad", "Delhi", 6500)
weekdays = ("Monday", "Tuesday", "Wednesday", "Thursday")

print(weekdays.count("Monday"))
print(weekdays.index("Wednesday"))

