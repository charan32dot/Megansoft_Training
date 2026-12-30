def warehouse():
  for product_id in range(1,1001):
    if product_id % 5 == 0:
      print("Defective",product_id)
      continue

    yield product_id

scanner = warehouse()

print("verified",next(scanner))
print("verified",next(scanner))
print("verified",next(scanner))
print("verified",next(scanner))
print("verified",next(scanner))
print("verified",next(scanner))
print("verified",next(scanner))
