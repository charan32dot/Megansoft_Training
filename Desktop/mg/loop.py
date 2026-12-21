# IF STATEMENT

# 1
rain = True

if rain:
    print("I will stay at home")

# 2
money = 500

if money >= 200:
    print("I will watch a movie")

# 3
battery = 15

if battery < 20:
    print("Charge the phone")

# 4
attendance = 80

if attendance >= 75:
    print("Eligible for exams")

# 5
balance = 2000

if balance >= 1000:
    print("I will go shopping")

# IF - ELSE

# 1
rain = False

if rain:
    print("I will stay at home")
else:
    print("I will go outside")

# 2
ticket_available = False

if ticket_available:
    print("I will watch a movie")
else:
    print("I will stay at home")

# 3
weekend = True

if weekend:
    print("I will go out")
else:
    print("I will go to office")

# 4
balance = 500

if balance >= 1000:
    print("Payment successful")
else:
    print("Insufficient balance")

# 5
hungry = True

if hungry:
    print("I will order food")
else:
    print("I will skip ordering")

# IF - ELIF - ELSE

# 1
weather = "cloudy"

if weather == "rainy":
    print("Take an umbrella")
elif weather == "sunny":
    print("Wear sunglasses")
else:
    print("Enjoy the weather")

# 2
money = 500

if money >= 1000:
    print("Watch a premium movie")
elif money >= 200:
    print("Watch a normal movie")
else:
    print("Stay at home")

# 3
money = 100

if money >= 500:
    print("Book a cab")
elif money >= 50:
    print("Take a bus")
else:
    print("Walk to destination")

# 4
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

# 5
food = "pizza"

if food == "biryani":
    print("Order biryani")
elif food == "pizza":
    print("Order pizza")
else:
    print("Cook at home")

# FOR LOOP

# 1
activities = ["Wake up", "Breakfast", "Study", "Sleep"]

for activity in activities:
    print(activity)

# 2
items = ["Milk", "Eggs", "Bread", "Fruits"]

for item in items:
    print("Buy", item)

# 3
for day in range(1, 8):
    print("Day", day)

# 4
movies = ["Avatar", "Titanic", "Avengers"]

for movie in movies:
    print("I want to watch", movie)

# 5
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

for day in days:
    print("I will go to office on", day)

# WHILE LOOP

# 1
battery = 10

while battery < 100:
    battery += 10
    print("Battery:", battery)

# 2
money = 100

while money < 500:
    money += 100
    print("Savings:", money)

# 3
glasses = 0

while glasses < 5:
    glasses += 1
    print("Drank", glasses, "glasses")

# 4
hours = 0

while hours < 3:
    hours += 1
    print("Completed", hours, "hour")

# 5
bus_arrived = False

while not bus_arrived:
    print("Waiting for bus")
    bus_arrived = True

print("Bus arrived")