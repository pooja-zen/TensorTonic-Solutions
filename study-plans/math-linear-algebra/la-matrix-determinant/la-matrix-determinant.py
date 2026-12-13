import numpy as np

def matrix_determinant(A0: list) -> float:
    """
    Returns the determinant as a Python float.
    """
    def determinant(A): 
        det=0
        for j in range (0,len(A[0])):
            for k in range (0,len(A[0])):
                if  j != k :
                    mult = A[len(A)-1][k] 
                    
            det = det+ (-1) ** j * A[len(A)-2][j] * mult
        return det
    
    # def matrix_c(B):
    #     for 
    if len(A0) == 1:
        sol = A0[0][0]
    elif len(A0) == 2:
        B = A0
        sol = determinant(B)
    elif len(A0) == 3:
        sol = 0
        for i in range (0,len(A0)):  
            B = np.zeros(((len(A0)-1), (len(A0)-1)))
            count = 0
            for i2 in range (0,len(A0[0])-1):  
                if i == count:
                    count = count+1 
                
                B[0,i2] = A0[len(A0)-2][count]
                B[1,i2] = A0[len(A0)-1][count]
                count =count + 1
            sol = sol+ (-1)**i *A0[len(A0)-3][i] * determinant(B)
    else:
        sol = np.linalg.det(A0)
    
    return sol