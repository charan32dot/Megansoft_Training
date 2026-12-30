weeknd = ["save your tears","blinding lights", ["starboy","popular"]]

playlist = iter(weeknd) 
#playlist = weeknd.__iter__()                            

print(next(playlist))     
print(playlist.__next__())



nested_playlist = iter(next(playlist))

print(next(nested_playlist))
print(next(nested_playlist))
print(next(nested_playlist,"finished"))


# students = ["Charan", "Karthik", "Rahul"]

# result = iter(enumerate(students))

# print(next(result))
# print(next(result))


# students = ["Charan", "Ujwal", "Rahul"]
# marks = [90, 85, 95]

# result = iter(zip(students, marks))

# print(next(result))
# print(next(result))