# 1. X – 3Y + Z = -5
# 2. -3X –Y –Z = 1
# 3. 2X –2Y + 3Z = 1

# Find X, Y, Z ? Ans : - -2, 2, 3


import numpy as np

#coefficient matrix
A=np.array([
    [1,-3,1],
    [-3,-1,1],
    [2,-2,3]])
   

#constant matrix B

B=np.array([-5,1,1])

#solving for x ,y,z

solution =np.linalg.solve(A,B)

print(f"x={solution[0]},y={solution[1]},z={solution[2]}")