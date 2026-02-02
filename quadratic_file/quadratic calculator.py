import math


#standard quadratic equation ax^2 + bx + c =0 a, b, c are real numbers
def quadratic_cal( a, b, c): 
    discriminant = b**2 - 4*a*c
    #the variable will use th quadratic formular (-b +-(b^2-4ac)^1/2)/(2a)
    try:
        if discriminant > 0:
            square_root = math.sqrt(discriminant) /  (2 * a)
            root1 = (-b + square_root) 
            root2 = (-b - square_root) 
            print(f"root1: {root1}")
            print(f"root2: {root2}")

        elif discriminant == 0:
            root = -b / (2 * a)
            print(f"root: {root}")
            
        else:
            real_part = -b / (2 * a)
            imaginary_part = math.sqrt(abs(discriminant)) / (2*a)
            print(f" root1: {real_part} + {imaginary_part}(i) ")
            print(f" root2: {real_part} + {imaginary_part}(i)")
    except ZeroDivisionError:
        print("You can't Divide with 0!! ")
        return
    print("if you do have more question, we would love to help 😊😊")

#isers to imput their non-zero value in each variable
print("with the standard quadratic formular ax^2 + bx + c =0 a, b, c are real numbers")
a = float(input("input your a: "))
b = float(input("input your b: "))
c = float(input("input your c: "))


