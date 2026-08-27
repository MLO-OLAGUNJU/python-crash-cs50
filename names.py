# import sys
# names= ["EMMA", "RODRIGO", "BRIAN", "DAVID"]

# name = input("Name: ")

# for n in names:
#     if name.upper() == n or name.lower() == n:
#         print("Found")
#         sys.exit(0)

# print("Not found")
# sys.exit(1)


import sys
names= ["EMMA", "RODRIGO", "BRIAN", "DAVID"]

name = input("Name: ")

if name.upper() in names or name.lower() in names:
        print("Found")
        sys.exit(0)

print("Not found")
sys.exit(1)