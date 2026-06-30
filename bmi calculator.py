weight = float(input("enter your weight"))
height = float (input("enter your height"))
bmi = lambda w,h:w/(h*h)
print("bmi=",bmi(weight,height))