import numpy as np 
matrix = np.array([[2,9,8],
                  [3,6,9],
                  [4,1,10]])


rank = np.linalg.matrix_rank(matrix)

print(f"Matrix Rank: {rank}")