# spotify playlist (LIST)
Playlist1 = ["Perfect","Perfect","Believer", "Heat Waves"]
Playlist2 = ["Cold","faded","closer"]

# if we want to add two playlists
Playlist =  Playlist1+Playlist2
print(Playlist)

# if we want to add new song
Playlist1.append("blinding Lights")
print(Playlist1)

# if we want to add multiple songs
Playlist1.extend(["cradles", "Levitating"])
print(Playlist1)

# if we want to add new song at specific index
Playlist1.insert(1, "Memories")
print(Playlist1)


# if we want to remove song from playlist
Playlist1.remove("Heat Waves")   
print(Playlist1)

# if we want to remove song from playlist at specific index
Playlist1.pop(1)
print(Playlist1)

# if we want to find song position in playlist
position = Playlist1.index("Perfect")
print(position)

# if we want to count how many times a song is present in playlist
count = Playlist1.count("Perfect")  
print(count)

# if we want to sort the playlist
Playlist1.sort()
print(Playlist1)

# if we want to reverse the playlist
Playlist1.reverse()  
print(Playlist1)

# if we want to clear the playlist
Playlist1.clear()
print(Playlist1)

# GPS Location Tracker (TUPLE)

location1 = (17.3850, 78.4867)
location2 = (13.0827, 80.2707)

# 1 Indexing - Access elements
print("Latitude:", location1[0])
print("Longitude:", location1[1])

# 2 Negative Indexing
print("Last coordinate:", location1[-1])

# 3 Slicing - Extract elements
print("First coordinate:", location1[0:1])

# 4 len() - Count total elements
print("Total coordinates:", len(location1))

# 5 count() - Count occurrences
coordinates = (17.3850, 78.4867, 17.3850)
print("Latitude count:", coordinates.count(17.3850))

# 6 index() - Find element position
print("Latitude position:", coordinates.index(17.3850))

# 7 in - Check element existence
print("Is latitude available?", 17.3850 in location1)

# 8 Concatenation - Combine two tuples
combined_locations = location1 + location2
print("Combined locations:", combined_locations)

# 9 Repetition - Repeat tuple elements
print("Repeated location:", location1 * 2)



# student enrollment (SET)
Python = {101, 102, 103, 104, 105}
Java = {103, 104, 105, 106, 107}
AI = {108, 109, 110}

print("Python Students:", Python)
print("Java Students:", Java)
print("AI Students:", AI)

# if we want to add new student
Python.add(111)
print("After adding student:", Python)

# if we want to add multiple students
Python.update([112, 113])
print("After adding multiple students:", Python)

# if we want to remove a student (if not present it will raise error)
Python.remove(102)
print("After removing student:", Python)

# if we want to remove a student (if not present it will not raise error)
Python.discard(120)
print("After discard:", Python)

# if we want to remove a random student from Python
removed_student = Python.pop()
print("Removed student:", removed_student)
print("After pop:", Python)


# if we want to find out how many students are enrolled in all courses 
AllStudents = Python.union(Java, AI)
print("All enrolled students:", AllStudents)

# if we want to find out how many students are enrolled in both Python and Java
CommonStudents = Python.intersection(Java)
print("Students in both Python and Java:", CommonStudents)

# if we want to find out how many students are enrolled in Python but not in Java
OnlyPython = Python.difference(Java)
print("Only Python students:", OnlyPython)

# if we want to find out how many students are enrolled in Java but not in Python
DifferentStudents = Python.symmetric_difference(Java)
print("Students in only one course:", DifferentStudents)

# if we want to check if a student is enrolled in Python
print("Is student 103 enrolled in Python?", 103 in Python)

# if we want to check total number of students enrolled in Python
print("Total Python students:", len(Python))

# check if all students of Python are part of All Students
print("Are common students part of all students?", CommonStudents.issubset(AllStudents))

# check if All Students contains all students of Python
print("Does AllStudents contain Python students?", AllStudents.issuperset(Python))

# check if Python and AI students are completely different
print("Are Python and AI students completely different?", Python.isdisjoint(AI))

# if we want to create a copy of Python students
Backup = Python.copy()
print("Backup of Python students:", Backup)

# if we want to clear all students from Python
Backup.clear()
print("After clearing backup:", Backup)



# Inventory Management (DICTIONARY)
inventory = {
    "ID1": {
        "name": "Laptop",
        "price": 55000,
        "stock": 10,
        "category": "Electronics"
    },
    "ID2": {
        "name": "Mouse",
        "price": 800,
        "stock": 25,
        "category": "Accessories"
    },
    "ID3": {
        "name": "Keyboard",
        "price": 1500,
        "stock": 15,
        "category": "Accessories"
    }
}

print("Inventory:", inventory)

# if we want to access a specific item by its ID (raises KeyError if the key doesn't exist)
print("Laptop Details:", inventory["ID1"])

# if we want to access a specific item by its ID using get() (returns None if the key doesn't exist)
print("Mouse Details:", inventory.get("ID2"))

# if we want to see all product IDs in the inventory
print("Product IDs:", inventory.keys())

# if we want to see all product details in the inventory
print("Product Details:", inventory.values())

# if we want to see all product IDs and their details in the inventory
print("All Inventory Items:", inventory.items())

# if we want to add a new product to the inventory
inventory["ID4"] = {
    "name": "Monitor",
    "price": 12000,
    "stock": 8,
    "category": "Electronics"
}
print("After adding product:", inventory)

# if we want to update the price and stock of an existing product
inventory["ID1"].update({"price": 52000, "stock": 12})
print("After updating laptop:", inventory["ID1"])

# if we want to check if a specific product ID exists in the inventory
print("Is ID1 available?", "ID1" in inventory)

# if we want to see the total number of products in the inventory
print("Total products:", len(inventory))

# if we want to remove a product from the inventory ( raises error if the mentioned id is not there)
removed_product = inventory.pop("ID3")
print("Removed product:", removed_product)
print("After pop:", inventory)

# if we want to remove a product lastly added from the inventory
last_product = inventory.popitem()
print("Removed last product:", last_product)
print("After popitem:", inventory)

# if we want to backup the inventory
backup = inventory.copy()
print("Inventory backup:", backup)

# if we want to delete a specific product from the inventory
del inventory["ID2"]
print("After deleting product:", inventory)

# if we want to clear the entire inventory
inventory.clear()
print("After clearing inventory:", inventory)

