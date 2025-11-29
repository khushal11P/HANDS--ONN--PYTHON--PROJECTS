x = int(
    input(
        "1. Do you want to convert weight from pound's(lbs) to kilo's(kg)\n2. Do you want to convert weight from kilo's(kg) to pound's(lbs)\nEnter your choice : "
    )
)
if x == 1:
    pound = int(input("Enter the weight in pound's(lbs) : "))
    kilo = int(pound * 0.45359237)
    print(f"The conversion of {pound}lbs is {kilo}kgs")
elif x == 2:
    kilo = int(input("Enter the weight in kilo's(kg) : "))
    pound = int(kilo / 0.45359237)
    print(f"The conversion of {kilo}kgs is {pound}lbs")
else:
    print("Please choose one of the options")
