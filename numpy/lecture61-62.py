import numpy as np
# K=np.array([45,98,12,56,86])
# K.sort()
# print(K)
# ----------------
# K=np.array([[45,98,12],[56,86,47],[57,34,79]])
# print(K)
# K.sort()
# print(K)

# ----------------
# K=np.array([[45,98,12],[56,86,47],[57,34,79]])
# print(K)
# K.sort(axis=0) # 0 will sort coloumn wise and 1 will do it row wise, default 1
# print(K)

# ----------------
# A1=np.array([45,98,12])
# A2=np.array([56,86,47])
# A3=np.concatenate((A1,A2))
# print(A3)

# ------------------
# A1=np.array([[45,98,12],[9,5,7],[83,68,24]])
# A2=np.array([[4,9,1],[9,5,7]])
# A3=np.concatenate((A1,A2),axis=0)
# print(A3)

# ------------------
# A1=np.array([[45,98,12],[9,5,7],[83,68,24]])
# A2=np.array([[4,6,9,1],[9,5,7,4],[9,5,7,7]])
# A3=np.concatenate((A1,A2),axis=1)
# print(A3)

# ------------------
# reshaping arrays

# A1=np.array([[45,98,12,9,5,7,83,68,24]])
# k=A1.reshape((9,1))
# print(k)

# A1=np.array([[45,98,12,9,5,7,83,68,24]])
# k=A1.reshape((3,3))
# print(k)

# A1=np.array([[45,98,12,9,5,7,83,68,24]])
# k=A1.reshape((1,9))
# print(k)

# ----------------------
# A1=np.array([[45,98,12,9,5,7,83,68,24]])
# k=A1.reshape((1,-1)) # single dimesion or (-1,1)
# print(k)

# A1=np.array([[45,98,12,89,9,5,7,83,68,24]])
# k=A1.reshape((2,5))
# print(k)

# ---------------------
# Splitting arrays

# A=np.array([[10,-7,0,20],
#             [-5,1,200,400],
#             [30,1,-1,4],
#             [1,2,0,4],
#             [0,1,0,2]])
# z=np.split(A,[2,3])
# print(z)

# ------------------------
# Statistical operations on arrays

# A1=np.array([7,8,9,9,8,7,6,7,8,5])
# print(A1.max())

# --------------------------
# A1=np.array([[7,8,9],[9,8,7],[6,7,8]])
# print(A1.max())

# --------------------------
# A1=np.array([[7,8,9],[9,8,7],[6,7,8]])
# print(A1.max(axis=0))

# --------------------------
# A1=np.array([[7,8,9],[9,8,7],[6,7,8]])
# print(A1.max(axis=1))

# --------------------------
# A1=np.array([[7,8,9],[9,8,7],[6,7,8]])
# print(A1.sum()) # sum of whole matrix

# --------------------------
# A1=np.array([[7,8,9],[9,8,7],[6,7,8]])
# print(A1.sum(axis=0))

# --------------------------
A1=np.array([[7,8,9],[9,8,7],[6,7,8]])
print(A1.sum(axis=1))
