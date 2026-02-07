class Cramer:
    def __init__(self):
        pass

    def determinant(self, matrix):
        n = len(matrix)

        if n == 1:
            return matrix[0][0]

        if n == 2:
            return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

        det = 0

        for i in range(n):
            det += ((-1) ** i) * matrix[0][i] * self.determinant(self.minor(matrix, 0, i))

        return det

    def minor(self, matrix, row, col):
        return [row[:col] + row[col + 1:] for row in (matrix[:row] + matrix[row + 1:])]

    def get_coefficients_and_constants(self):
        n = int(input("Enter the number of variables: "))

        print("Enter the coefficients of the variables:")
        coefficients = []
        for i in range(n):
            row = list(map(float, input().split()))
            coefficients.append(row)

        constants = list(map(float, input("Enter the constants on the right side: ").split()))

        return coefficients, constants

    def cramer_rule(self, coefficients, constants):
        det_A = self.determinant(coefficients)

        if det_A == 0:
            raise ValueError("The system of equations is singular, and Cramer's Rule cannot be applied.")

        n = len(constants)
        solutions = []

        for i in range(n):
            matrix_i = [row[:] for row in coefficients]  # Create a copy of the matrix
            for j in range(n):
                matrix_i[j][i] = constants[j]

            solutions.append(self.determinant(matrix_i) / det_A)

        return solutions

    def solve(self):
        coefficients, constants = self.get_coefficients_and_constants()
        try:
            solutions = self.cramer_rule(coefficients, constants)
            print("Solution:", solutions)
        except ValueError as e:
            print(e)


class Permutation_combination:
    def __init__(self, n, r):
        self.n = int(n)
        self.r = int(r)
        self.perm_result = None

    def permutation(self):
        total1 = 1
        for i in range(self.n + 1):
            if i == 0:
                continue
            else:
                total1 = total1 * i
        print("n =", self.n)
        total2 = 1
        for i in range(self.r + 1):
            if i == 0:
                continue
            else:
                total2 = total2 * i
        print("r =", self.r)
        denominator = self.n - self.r
        for i in range(denominator):
            if i == 0:
                continue
            else:
                denominator = denominator * i

        if denominator == 0:
            self.perm_result = "Invalid Input: Please Try Again"
        else:
            self.perm_result = f"Permutation: {total1 / (denominator)}"
            return self.perm_result

    def combination(self):
        total1 = 1
        for i in range(self.n + 1):
            if i == 0:
                continue
            else:
                total1 = total1 * i
        total2 = 1
        for i in range(self.r + 1):
            if i == 0:
                continue
            else:
                total2 = total2 * i
        denominator = self.n - self.r
        for i in range(denominator):
            if i == 0:
                continue
            else:
                denominator = denominator * i

        if denominator == 0:
            self.comb_result = ""

        else:
            self.comb_result = f"Combination: {total1 / (denominator * total2)}"
            return self.comb_result

import random

def coin_flip():
    return random.choice(["Heads", "Tails"])

def coin_game():
    print("\nCoin Game\n")
    coins = int(input("Choose how many coins: "))
    win = 0
    inp = []
    ans = []

    for i in range(coins):
        valid_input = False
        while not valid_input:
            todoroki = str(input("Coin {}. Heads or Tails: ".format(i + 1)))
            result = coin_flip()

            if todoroki == "Heads" or todoroki == "Tails":
                valid_input = True

                if todoroki == "Heads":
                    inp.append(0)
                elif todoroki == "Tails":
                    inp.append(1)

                if result == "Heads":
                    ans.append(0)
                elif result == "Tails":
                    ans.append(1)

                if todoroki == result:
                    win += 1
            else:
                print("Invalid input for Coin {}. Please choose either 'Heads' or 'Tails'.".format(i + 1))

    print("\nDealer: ")
    for i in ans:
        if i == 0:
            print("Heads")
        elif i == 1:
            print("Tails")

    print("\nYou: ")
    for i in inp:
        if i == 0:
            print("Heads")
        elif i == 1:
            print("Tails")

    print("\nScore: {}".format(win))

    if win == coins:
        print("Congratulations! You guessed all coins correctly.")
    else:
        print("Better luck next time. You didn't guess all coins correctly.")








