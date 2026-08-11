weight = input("Weight in lbs =  ")
height = input("Height in foots = ")
convert_a = 0.45 * float(weight)
print(convert_a)
convert_b = (0.30 * float(height))**2
print(convert_b)
bmi = float(convert_a) / float(convert_b)
print(bmi)
if bmi < 18.5:
    print('Under weight')
elif bmi >= 18.5 and bmi <= 25:
    print('Fit')
elif bmi >= 25 and bmi <= 29.9:
    print('Over weight, go to Gym')
elif bmi >= 29.9 and bmi <= 34.9:
    print('Obese, control yourself and do running and exercise')
else:
    print('Extremely obese, I have no words for you')
