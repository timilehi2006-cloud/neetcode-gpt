class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
       
       # this is x as init is x in gradient descent we are esentially finding the gradient of the curve where x = 0 after n amount of iterations 

       # init = x calculate the update rule, the update rule decreases x as the iterations increase 
        x = init 

        for i in range(iterations):
            x = x - learning_rate * (2 * x)
        return round(x,5)
        pass
