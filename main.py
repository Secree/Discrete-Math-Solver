import OneForAll as deku

print("\n\nChoose what you want to try")
print("\n")
print("1.Cramer\n2.Permutation/Combination\n3.Game of Probability\n4.Linear Function and Discrete Time Signals")
print("\nType 0 to exit")


gragus = ""

while gragus != "0":
    gragus = input("\nChoose: ")
    if(gragus == "1"):
        print(("\nCramer Rule\n"))
        solver = deku.Cramer()
        coefficients, constants = solver.get_coefficients_and_constants()
        try:
            solutions = solver.cramer_rule(coefficients, constants)
            print("Solution:", solutions)
        except ValueError as e:
            print(e)
    elif(gragus == "2"):
        print("\nPermunation/Combination\n")
    elif(gragus == "3"):
        print("\nGame of Probability\n")

