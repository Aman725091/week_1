import numpy as np
# empty=np.empty((2,3))
# identity=np.eye(3,3)
# print(identity)
# print(empty)
import numpy as np

# # Define x and y before using them in meshgrid
# x = np.array([1, 2, 3])  # X-coordinates
# y = np.array([4, 5])     # Y-coordinates

# # Now, meshgrid will work correctly
# X_ij, Y_ij = np.meshgrid(x, y, indexing='ij')

# print("X (ij indexing):\n", X_ij)
# print("Y (ij indexing):\n", Y_ij)
arr_3d = np.array([[[1], [2], [3]]])  # Shape (1, 3, 1)
squeezed = np.squeeze(arr_3d)  # Removes single-dimensional entries
print(squeezed.shape)  # (3,)
