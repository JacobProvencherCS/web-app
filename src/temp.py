import random
import operator
import pandas as pd
import numpy as np
import numpy.typing as npt
from sympy import isprime
from sympy.ntheory import divisors


class Arithmatique:
    def __init__(self, nb_operations: int, low_bound: int, hihgh_bound: int):
        
        self.n: int = nb_operations

        self.low_bound: int = low_bound
        self.high_bound: int = hihgh_bound

        self.op_LUT = {
            "+": operator.add,
            "-": operator.sub,
            "x": operator.mul,
            "/": operator.truediv,
        }

    def is_integer(self, num):
        return num % 1 == 0
    
    def get_random_operator(self) -> str:
        return random.choice(list(self.op_LUT.keys()))

    def get_random_integer(self, array: npt.NDArray) -> int:

        # arbitrary prime num to start while loop
        num = 3
        while isprime(abs(num)):
            num = random.choice(array[~np.isin(array, [-1, 0, 1])])

        return num

    def get_factors(self, numerator: int) -> npt.NDArray[np.integer]:

        factors = np.array(divisors(numerator))
        remove_trivial = (factors == np.abs(numerator)) | (np.abs(factors) == 1)

        return factors[~remove_trivial]

    def get_random_expr(self) -> tuple:
        
        n_range = np.arange(self.low_bound, self.high_bound+1)
        operator = self.get_random_operator()
        num1 = self.get_random_integer(n_range)

        if operator == "/":
            num2 = np.random.choice(self.get_factors(num1))
        else:
            num2 = self.get_random_integer(n_range)

        return (operator, num1, num2)
    
    def get_n_expressions(self, n: int) -> list[tuple]:
        return [self.get_random_expr() for n in range(n)]
    
    def compute_operation(self, operator: str, num1: int, num2: int):
        return self.op_LUT[operator](num1, num2)

    def __str__(self) -> str:
        
        expressions: list[tuple] = self.get_n_expressions(self.n)

        result = []
        for i, values in enumerate(expressions, start=1):
            
            answer = self.compute_operation(*values)
            operator, num1, num2 = values
            
            string = f"{i}) {num1} {operator} {num2} = {answer}"
            
            result.append(string)

        return "\n".join(expr for expr in result)


if __name__ == "__main__":

    session = Arithmatique(10, -500, 5000)
    print(session)
