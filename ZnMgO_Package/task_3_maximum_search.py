
stress = [0, 4.1, 8.0, 10.5, 9.2, 7.0]   # replace with your real stress data

uts = stress[0]           
for s in stress:         
    if s > uts:           
        uts = s            

print("Ultimate tensile strength =", uts)