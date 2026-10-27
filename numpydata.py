import numpy as np
mat_a=np.matrix("3,1,2;3,2,5;6,7,8")
print("Matrix:")
print(mat_a)

det_a=np.linalg.det(mat_a)
print("Determinant:")
print(det_a)

inv_a=np.linalg.inv(mat_a)
print("Inverse:")
print(inv_a)