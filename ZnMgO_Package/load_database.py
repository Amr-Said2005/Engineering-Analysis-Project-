import os

def load_database(folder):

    file_names = ["strain_stress0", "strain_stress12_5", "strain_stress25",
                  "strain_stress37_5", "strain_stress50", "strain_stress62_5",
                  "strain_stress75", "strain_stress87_5", "strain_stress100"]
    
    compositions = [0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1]

    strain = []
    all_stresses = []

    for k in range(len(file_names)):
        path = os.path.join(folder, file_names[k])
        if not os.path.exists(path):
            print("Missing database file", path)
            return None

        file_strain = []
        file_stress = []
        data_file = open(path, "r")
        for line in data_file:
            parts = line.split()
            if len(parts) >= 2:
                file_strain.append(float(parts[0]))
                file_stress.append(float(parts[1]))
        data_file.close()

        if k == 0:
            strain = file_strain
        all_stresses.append(file_stress)

    return compositions, strain, all_stresses

    
