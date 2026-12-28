import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        # return np.round(your_answer, 4)

        # first to remove the overflow error remove the max(z) 
        z = z - np.max(z)
        # exponentiate the entire each element in the array using np 
        expZ = np.exp(z)
        # round the divide of each element in the array by the sum of each element in the array 
        return np.round(expZ/np.sum(expZ),4)
        pass
