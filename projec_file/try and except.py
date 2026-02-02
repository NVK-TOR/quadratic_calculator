try:
    age = int(input("AGE: "))
    income = 2000
    risk = income /age
    print(age)
    print(risk)
except ValueError:
    print("Invalid value input a numerical value")
except ZeroDivisionError:
    print("You don't have sense, can 0 be used to divide any number😒😒")