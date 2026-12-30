import copy

passenger1 = {
    "booking_details": {
        "name": "karthik",
        "pickup": "gachibwoli",
        "destination": "kakinada",
        "seat": 12
    },

    "payment_details": {
        "amount": 1200,
        "mode": "UPI"
    }
}

passenger2 = copy.deepcopy(passenger1)

passenger2["name"] = "rahul"
passenger2["pickup"] = "miyapur"
passenger2["destination"] = "vizag"
passenger2["seat"] = 22
passenger2["amount"] = 1500
passenger2["mode"] = "card"

print(passenger1)
print(passenger2)