ZnMgO Design Package - ENGR 3202, Fall 2026
Finds the Mg content x of Zn(1-x)Mg(x)O that gives one desired mechanical
property, then plots the stress-strain curve of that alloy.

HOW TO RUN
    1. Python 3 with matplotlib installed (used only for the plot).
    2. Open a terminal in this folder and run:
           python main.py
       (or open main.py in Spyder or VS Code and press Run)
    3. Answer the menus:
           property to set         1 Young's modulus, 2 toughness, 3 ultimate strength
           derivative order        1 O(h), 2 O(h^2)
           integration method      1 Simpson, 2 trapezoidal
           interpolation order     1 linear, 2 quadratic, 3 cubic
           root-finding method     1 bisection, 2 Newton-Raphson
           desired value           any number inside the range the program prints
    4. The program prints x, the three mechanical properties, a summary of
       the numerical methods, and opens the stress-strain plot.

DATABASE
    Stress_strain_dataset/ holds the 9 curves (x = 0, 12.5, ..., 100 %).
    Each file has two columns: strain (%) and stress (GPa), 81 rows.
    main.py finds the folder next to itself, so the package can be unzipped
    anywhere.

UNITS
    Young's modulus  GPa      (slope in GPa per % strain x 100)
    Toughness        GJ/m^3   (area in GPa x % strain / 100)
    Strength         GPa

FILES
    main.py                              user input, steps 1 to 7, output
    load_database.py                     reads the 9 curves
    task_1_differentiation.py            O(h) and O(h^2) forward difference
    task_2_trapezoidal_integration.py    trapezoidal rule
    task_2_simpson_integration.py        Simpson's rule (1/3, with 3/8 if needed)
    task_2_simpson_13.py                 Simpson 1/3 over a range of points
    task_2_simpson_38.py                 Simpson 3/8 over four points
    task_3_maximum_search.py             largest value by comparison
    task_4_linear_interpolation.py       1st-order Newton polynomial
    task_4_quadratic_interpolation.py    2nd-order Newton polynomial
    task_4_cubic_interpolation.py        3rd-order Newton polynomial
    task_4_newton_interpolation.py       picks the order from the number of points
    task_4_fit_property.py               chooses the compositions around the target
    task_5_bisection.py                  bisection
    task_5_newton_raphson.py             Newton-Raphson
    task_5_linear_slope.py               slope of the 1st-order polynomial
    task_5_quadratic_slope.py            slope of the 2nd-order polynomial
    task_5_cubic_slope.py                slope of the 3rd-order polynomial
    task_5_newton_slope.py               picks the slope from the number of points
    task_6_interpolate_curve.py          stress-strain curve of the new alloy
    task_6_plot_stress_strain.py         plot
    task_7_mechanical_properties.py      the three properties of any curve

VALIDATION
    Run each task_N_validate_*.py file. Every line prints PASS or FAIL
    against a textbook example with a known answer.
