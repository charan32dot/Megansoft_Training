import copy

transaction1 = {
    "name":"charan",
    "movie":"DOOMSDAY",
    "price":[200]
}

transaction2 = copy.copy(transaction1)

transaction2["movie"] = "DUNE 3"
transaction2["price"].append(150)

print(transaction1)
print(transaction2)