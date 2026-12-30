import copy

product1 = {
    "name": "Laptop",
    "price": 50000,
    "specifications": ["8GB RAM", "256GB SSD"]
}

product2 = copy.copy(product1)

product2["name"] = "Gaming Laptop"
product2["specifications"].append("Graphics Card")

print("Original Product:", product1)
print("Copied Product:", product2)

# nested lists share the same space thats why appending graphics card tp 2nd product made change in 1st product also
# 2nd product name changed but not 1st product bcz not shared