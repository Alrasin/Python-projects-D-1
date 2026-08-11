weight = float(input('Weight = '))
unit = input('(L)bs or (K)g: ')

if unit == 'L' or unit == 'lbs' or unit == 'l':
    weight_in_Kg = weight * 0.45
    print(f'{weight_in_Kg} Kg')

elif unit == 'K' or unit == 'kg':
    weight_in_lbs = weight * 2.2
    print(f'{weight_in_lbs} pounds')
else:
    print('Error')