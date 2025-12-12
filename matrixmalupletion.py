import numpy as np
#1.create a 3 by 3 matrix
matrix=np.array([[-10,3,9],[10,9,5],[7,-8,5]])
matrix1=np.array([[-10,-4,9],[9,-9,4],[-2,-5,-7]])
# matrix1=([[int(input(f"Enter the elemant ({i},{j}):")) for j in range(3)] for i in range(3)])
matrix=np.array(matrix)
# print("\nmatrix 3 * 3 :")
print(matrix)
#2.find determinanta
det=np.linalg.det(matrix)
print("\n determinant of 3*3 matrix:",det)
#3.row wise and column wise sumation
print("\n The row wise addition of matrix: ")
print(np.sum(matrix,axis=1))
print("\n The column wise addition matrix is:")
print(np.sum(matrix,axis=0))

#4.check wethor the matrix is symmatric and not
if np.array_equal(matrix,matrix.T):
    print("matrix is the symmetric")
else:
    print("matrix is not symmetric:")

#5.convert all the diagonal elemant is 0
# print(np.fill_diagonal(matrix,0))
np.fill_diagonal(matrix,0)
print(matrix)


#6.convert all the negative elemants is 0
# matrix_negative=np.array(matrix1)
print("\n The negative elemants in matrix1 is 0:")
matrix[matrix<0]=0
print(matrix)

#7.print the elemants which are greater the input
input_value=8
result=np.where(matrix > input_value)
print("Elemant greater then input value:",input_value)
print(matrix[result])
# print(matrix[matrix > input_value])

#.8 create the space matrix
rows,cols=3,3

space_matrix=np.zeros((rows,cols))
print(space_matrix)