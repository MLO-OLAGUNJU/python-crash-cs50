# people = {
#     "Xarter": "+2349038207894",
#     "Marter": "+2348061928711",
# }

# name = input("Name: ")
# if name in people:
#     print(f"Number: {people[name]}")


# people = {
#     "Xarter": "+2349038207894",
#     "Marter": "+2348061928711",
# }

# name = input("Name: ")
# if name in people:
#     number = people[name]
#     print(f"Number: {number}")


import csv

file = open("phonebook.csv", "a")


name = input("Name: ")
number = input("Number: ")

writer = csv.DictWriter(file, fieldnames=["name", "number"])
writer.writerow({"name": name, "number": number})
file.close()