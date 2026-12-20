# RLC Impedance and Resonance Explorer

**Course:** FEE 3131  
**Project:** MP120  
**Department:** Electrical Engineering

## 1. Project Overview

The RLC Impedance and Resonance Explorer is a Python-based engineering project designed to analyse the impedance and resonance characteristics of a series Resistor-Inductor-Capacitor (RLC) circuit.

The program automates electrical calculations and presents results through numerical outputs and graphical representations.

## 2. Project Objectives

- Calculate inductive reactance (X_L).
- Calculate capacitive reactance (X_C).
- Determine total circuit impedance (Z).
- Calculate resonant frequency.
- Determine quality factor and bandwidth.
- Generate graphs showing impedance and current responses.
- Store calculated results for further analysis.

## 3. Technologies Used

- Python
- NumPy
- Matplotlib
- CSV files
- Thonny IDE

## 4. Input, Process, Output and Storage (IPOS)

- **Input:** Circuit parameters such as resistance, inductance, capacitance and frequency.
- **Process:** Validation and calculation of electrical parameters.
- **Output:** Numerical results and graphical representations.
- **Storage:** Saving calculated results in CSV files.

## 5. Theoretical Background

The project uses the following equations:

**Inductive Reactance:**

XL = 2πfL

**Capacitive Reactance:**

XC = 1/(2πfC)

**Impedance:**

Z = √[R² + (XL − XC)²]

**Resonant Frequency:**

f₀ = 1/(2π√LC)

## 6. References

1. OpenStax, *College Physics 2e*, Section 23.12 – [RLC Series AC Circuits](https://openstax.org/books/college-physics-2e/pages/23-12-rlc-series-ac-circuits).

2. OpenStax, *University Physics Volume 2*, Section 15.5 – [Resonance in an AC Circuit](https://openstax.org/books/university-physics-volume-2/pages/15-5-resonance-in-an-ac-circuit).

3. Lenovo – [The Complete Guide to Input, Process, Output, and Storage in Computing](https://www.lenovo.com/us/en/glossary/ipos/).
