# ENGR 3202 Project: Zn(1-x)Mg(x)O materials design package

**Due 10:00 AM, 9 Dec 2026.** Submit one `.zip` on Canvas with the report PDF and the Python package.
Full statement: [reference/Project_Statement_ENGR3202_F26.pdf](reference/Project_Statement_ENGR3202_F26.pdf)

## Folder layout

```
ENGR analysis project/
  ZnMgO_Package/                 the code (this folder goes in the zip)
    main.py                      required file 1
    differentiation.py           required file 2
    simpson_integration.py       required file 3
    trapezoidal_integration.py   required file 4
    cubic_interpolation.py       required file 5
    bisection.py                 required file 6
    Stress_strain_dataset/       the 9 curves given by the course (x = 0, 12.5, ..., 100 %)
  report/
    figures/                     plots for the report
    screenshots/                 screen captures for the user manual (section h)
  reference/                     the project statement
  Stress_strain_dataset.zip      original database from the course
  _archive_AI_build_2026-11-13/  earlier AI-generated version, not to be submitted
```

The six `.py` files are empty. Add more files as needed: one function per file.

## What the package must do

The user gives **one** value: ultimate strength, Young's modulus, **or** toughness.

1. Young's modulus: slope of the curve near zero strain, using an O(h) or O(h²) derivative. Ask the user which order.
2. Toughness: area under the curve, using the Simpson rule(s) or the trapezoidal rule. Ask the user which method.
3. Ultimate strength: the largest stress, found by systematic comparison (no `max`).
4. Fit a 3rd-order Newton interpolating polynomial of the requested property against composition x.
5. Bisection: root of (polynomial − requested value) gives the composition x.
6. Stress-strain curve at that x: cubic Newton interpolation at every strain, using 4 of the 9 data sets. Plot it.
7. Compute the 3 properties of the new composition with the methods the user chose.

The output must clearly print the composition and its 3 mechanical properties, and summarize the numerical methods used.

Questions the statement asks you to think about:
- What if the requested value is outside the range the alloy can reach?
- What happens to cubic interpolation when x is very close to 0 % or 100 %?
- How does the package find and load the database?

## Code rules (grade deductions)

- [ ] Modular: every function in its own `.py` file.
- [ ] **No comments in the code.**
- [ ] No Python built-ins for integration, differentiation, interpolation, root finding or maximum finding, **not even `max`** (−2 points for each use).
- [ ] Plots are high quality, with labeled axes and legends where needed.
- [ ] Every numerical method function is validated with an example from the lecture, and that validation is in the report.

Bonus (up to 18/15):
- +2: user chooses 1st, 2nd or 3rd order interpolation, all implemented.
- +1: user can choose Newton-Raphson instead of bisection.

## Report outline (max 20 pages, Times New Roman 12, single spaced)

| | Section | Max length | Deduction if missing |
|---|---|---|---|
| a | Cover page | 1 page | −0.25 |
| b | Contributors, group selfie, contribution of each member | 1 page | −0.25 |
| c | Abstract | ½ page | −0.25 |
| d | Background of the problem (own words) | 1 page | −0.5 |
| e | Background on the numerical methods; equations typed in the word processor; in-text citations | 5 pages | −0.5 |
| f | Validation of each function on a problem with a known answer | 4 pages | −0.5 |
| g | Graphical flow chart of the code | 1 page | −0.5 |
| h | User manual with a case study and screen snapshots | 3 pages | **−2** |
| i | Difficulties and sources of error | ½ page | −0.25 |
| j | Conclusion and future improvements | ½ page | −0.25 |
| k | References, all cited in the text | 1 page | −0.25 |

Also: no plagiarism (up to −3), figures captioned and cited, equations not pasted as images.

## Grading

- Report 6, code 9, times a fraction from the oral discussion (15–20 min per group).
- In the oral, each member must run the code, explain its logic and any loop or if-statement (including code written by teammates), and answer a question on the numerical methods.

## AI use (from the statement)

AI tools are limited to debugging: explaining a line of the statement or an error message. Do not ask AI to write the code (for example, a 3rd-order Newton polynomial). Every member is responsible for every line.
