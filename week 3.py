#1.
l = int(input("enter the length of the zander in centimeter: "))
if (l < 42):
    print("release the fish back into the lake")
    print(f"the fish was caught below the size limit of {42-l}")
else:
    print("the zender is of right size")


#2
cls = input("enter the cabin class of the cruise ship")
if (cls == "LUX"):
    print("upper-deck cabin with a balcony")
elif (cls == "A"):
    print("above the car deck, equipped with a window")
elif (cls == "B"):
    print("windowless cabin above the car deck")
elif (cls == "C"):
    print("windowless cabin below the car deck")
else:
    print("invalid cabin class")

#3
sex = input("input enter your gender:")
hemo_value = float(input("enter your hemoglobin value:"))
if (sex == "Male"):
    if (134 <= hemo_value <= 167):
        print("your hemoglobin value is normal")
    elif (hemo_value < 134):
        print("your hemoglobin value is low")
    else:
        print("your hemoglobin value is high")
elif (sex == "Female"):
    if (117 <= hemo_value <= 155):
        print("your hemoglobin value is normal")
    elif (hemo_value < 117):
        print("your hemoglobin value is low")
    else:
        print("your hemoglobin value is high")

#4
year = int(input("enter the year"))
if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
    print("the given year is a leap year")
else:
    print("the given year is not a leap year")