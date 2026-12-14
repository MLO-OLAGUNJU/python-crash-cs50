s= input("Do you agree?")

if s.lower in ["Y", "yes"]:
    print("Agreed.")
elif s.lower in ["N", "no"]:
    print("Not agreed.")