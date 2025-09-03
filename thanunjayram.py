cent=float(input("enter te temperarture in degree centigrade:"))
#why do we multiply by 9/5?
#on celisius scale: 0 c = freezing, 100 c= boiling- different
#on farenheit scale: 32 f = freezing,212 f= boiling- diffe
#so, 100 c change=180f change
#THEREFOR , 1c= 180/100=9/5f
#
#Then we add 32 because 0 c corresponds to 32 f (offset adj
#apply the conversation FORMULA
#FORMULA: F=(C*9/5)+32
fahrenheit=(9/5)*cent+32
print(f'the converted temperature is {fahrenheit:.2f}')
