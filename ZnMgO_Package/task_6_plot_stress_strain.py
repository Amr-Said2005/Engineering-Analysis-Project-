import matplotlib.pyplot as plt
from task_3_maximum_search import find_max


def plot_stress_strain(strain, stress, x, zno_stress, mgo_stress):
    strength, peak_index = find_max(stress)
    percent = x * 100

    plt.figure(figsize=(8, 5), dpi=120)
    plt.plot(strain, zno_stress, "--", color="tab:blue", linewidth=1.2, label="Pure ZnO (x = 0 %)")
    plt.plot(strain, mgo_stress, "--", color="tab:red", linewidth=1.2, label="Pure MgO (x = 100 %)")
    plt.plot(strain, stress, "-", color="black", linewidth=2.2, label=f"Designed alloy (x = {percent:.2f} %)")
    plt.plot(strain[peak_index], strength, "o", color="tab:green", markersize=8,
             label=f"Ultimate strength = {strength:.3f} GPa")

    plt.xlabel("Strain (%)", fontsize=12)
    plt.ylabel("Stress (GPa)", fontsize=12)
    plt.title(f"Stress-strain curve of Zn$_{{1-x}}$Mg$_x$O for x = {percent:.2f} %", fontsize=13)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()
