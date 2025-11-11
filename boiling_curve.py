# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
# Name:         Aparna Subramaniam
# Section:      461 
# Assignment:   Boiling Curve
# Date:         09/17/2024

from math import*

#asking for excess temp from user
excess_temp= float(input("Enter the excess temperature: "))

#x and y coordinates for all the points
Ax = 1.3
Ay = 1000
Bx = 5
By = 7000
Cx = 30
Cy = 1.5e6
Dx = 120
Dy = 2.5e4
Ex = 1200
Ey = 1.5e6

#assuming the lines on the graph are linear...
slopeAB = (log10(By/Ay)/log10(Bx/Ax))
slopeBC = (log10(Cy/By)/log10(Cx/Bx))
slopeCD = (log10(Dy/Cy)/log10(Dx/Cx))
slopeDE = (log10(Ey/Dy)/log10(Ex/Dx))

#based on user input, the program picks a slope and enters an output for surface heat flux
if (excess_temp>1.3 and excess_temp<=5): 
    y=1000*(excess_temp/1.3)**slopeAB
    print(f'The surface heat flux is approximately {y:.0f} W/m^2')
    

elif (excess_temp>5 and excess_temp<=30): 
    y=7000*(excess_temp/5)**slopeBC
    print(f'The surface heat flux is approximately {y:.0f} W/m^2')
    
elif (excess_temp>30 and excess_temp<=120): 
    y=1.5e6*(excess_temp/30)**slopeCD
    print(f'The surface heat flux is approximately {y:.0f} W/m^2')
    
elif (excess_temp>120 and excess_temp<=1200): 
    y=2.5e4*(excess_temp/120)**slopeDE
    print(f'The surface heat flux is approximately {y:.0f} W/m^2')

#not in bound
#edge
else:
    print("Surface heat flux is not available")