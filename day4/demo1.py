
name=str(input("enter the name : "))
age= int(input("enter the age : "))
city=str(input("enter the city : "))


def show_details():
    print(f"name={name},age={age},city={city.upper()}")
    if age <=18:
        print(f"mintor")

    elif age >= 18 and age <=59:
        print(f"Adult")

    else:
         print(f"senior citizen")


show_details()

