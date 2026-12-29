import numpy as np
from numpy.typing import NDArray

class Solution:

    def get_model_prediction(self, X: NDArray[np.float64], weights: NDArray[np.float64]) -> NDArray[np.float64]:
        # X is (n, m), weights is (m,) -> return (n,) predictions
        # Round to 5 decimal places
        
        # perform matrix multiplication to attain the prediction for the model then using some weighted bias the error is achieved 
        prediction =  np.matmul(X,weights)
        return np.round(prediction,5)
        pass

    def get_error(self, model_prediction: NDArray[np.float64], ground_truth: NDArray[np.float64]) -> float:
        # Compute mean squared error between predictions and ground truth
        # Round to 5 decimal places
        MSE = np.sum((model_prediction - ground_truth)**2)/model_prediction.size
        return np.round(MSE,5)
        pass
