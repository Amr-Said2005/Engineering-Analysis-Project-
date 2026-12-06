import numpy as np

strain = np.linspace(0, 0.2, 201)
stress = 350 * np.tanh(100000 * strain / 350) + 600 * strain

order = int(input("Order of differentiation (1 = O(h), 2 = O(h^2)): "))

if order == 1:
    E = (stress[1] - stress[0]) / strain[1] - strain[0]
else:
    if order == 2:
        E = (-3 * stress[0] + 4 * stress[1] - stress[2]) / (2 * strain[1] - strain[0])
                
print("Young's modulus =", E, "MPa")

