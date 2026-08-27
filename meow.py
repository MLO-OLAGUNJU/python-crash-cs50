# for i in range(3):
#     print("meow")

def meow():
    print("meow")

for i in range(3):
    meow()


def main():
    meow(3)

def meow(n):
    for i in range(n):
        print("meow")

main()