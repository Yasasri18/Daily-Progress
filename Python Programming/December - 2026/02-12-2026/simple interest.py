#SIMPLE INTEREST
p=float(input("enter principal amount:"))
r=float(input("enter annual rate of interest:"))
t=float(input("enter time of years:"))
SI=p*r*t
print("simple interest:",SI)

OUTPUT:
enter principal amount:500000
enter annual rate of interest:12.5
enter time of years:2.0
simple interest: 12500000.0

#COMPOUND INTEREST
p=float(input("enter principal amount:"))
r=float(input("enter annual rate of interest:"))
t=float(input("enter time of years:"))
Amount=p*(1+r/100)**t
CI=Amount-p
print("compound interest:",CI)
print("Total Amount:",Amount)

OUTPUT:
enter principal amount:100000
enter annual rate of interest:2.5
enter time of years:4.7
compound interest: 12305.795213415884
Total Amount: 112305.79521341588
