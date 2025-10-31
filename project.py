menu = {
  'pizza':200,
  'burger':100,
  'sanduis':80,
  'pasta':120,
  'coffe':100
}

print("Welcome to our resturent, Here is our menu\n")

print("Pizza: 200 Taka\nBurger: 100 Taka\nSanduis: 80Taka\nPasta: 120 Taka\nCoffe: 100Taka")

order_total = 0

item1 = input("Enter the name of item:").lower().strip()

if item1 in menu:
  order_total += menu[item1]
  print(f"your item {item1} has been added to your order")
else:
  print(f"your order item {item1} is not availavle yet! ")


another_order = input("Do you want to add another item? (yes/no):").lower().strip()

if another_order == "yes":
  item2 = input("Enter the name of secand item:").lower().strip()
  if item2 in menu:
    order_total += menu[item2]
    print(f"Item {item2} has been added to order")
  else :
    print(f"your order item {item2} is not availavle yet! ")

print(f"The total amount of item is {order_total}")