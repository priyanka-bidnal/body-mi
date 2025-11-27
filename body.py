import sys
if len(sys.argv)==2:
    weight=sys.argv[0]
    height=sys.argv[1]
else:
    weight=60
    height=5
bmi=weight/(height*height)
print("BMI:",bmi)        