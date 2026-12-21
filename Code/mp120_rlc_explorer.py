import csv
import math

import matplotlib.pyplot as plt
import numpy as np


CONFIG_FILE = "parameters.csv"


def read_parameters(filename):
    values = {}

    with open(filename, newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        for line_number, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue

            if row[0].strip().lower() == "parameter":
                continue

            if len(row) != 2:
                raise ValueError(
                    f"Line {line_number} must contain a parameter and a value."
                )

            name = row[0].strip().lower()
            value = row[1].strip()

            if name in values:
                raise ValueError(f"Parameter '{name}' appears more than once.")

            values[name] = value

    required = {"r", "r2", "l", "c", "f_min", "f_max", "points", "v_rms"}
    missing = required - values.keys()

    if missing:
        raise ValueError(
            "Missing required parameter(s): " + ", ".join(sorted(missing))
        )

    def read_positive_number(name):
        try:
            number = float(values[name])
        except ValueError as error:
            raise ValueError(f"'{name}' must be numeric.") from error

        if not math.isfinite(number) or number <= 0:
            raise ValueError(f"'{name}' must be a positive finite number.")

        return number

    resistance = read_positive_number("r")
    resistance_2 = read_positive_number("r2")
    if resistance_2 == resistance:
        raise ValueError("'r2' must differ from 'r' for the current comparison.")
    inductance = read_positive_number("l")
    capacitance = read_positive_number("c")
    f_min = read_positive_number("f_min")
    f_max = read_positive_number("f_max")

    try:
        points_value = float(values["points"])
    except ValueError as error:
        raise ValueError("'points' must be a whole number.") from error

    if (
        not math.isfinite(points_value)
        or not points_value.is_integer()
        or points_value < 2
    ):
        raise ValueError("'points' must be a whole number of at least 2.")

    points = int(points_value)

    if f_max <= f_min:
        raise ValueError("'f_max' must be greater than 'f_min'.")

    voltage = read_positive_number("v_rms")

    return (
        resistance,
        resistance_2,
        inductance,
        capacitance,
        f_min,
        f_max,
        points,
        voltage,
    )


def main():
    try:
        (
            resistance,
            resistance_2,
            inductance,
            capacitance,
            f_min,
            f_max,
            points,
            voltage,
        ) = read_parameters(CONFIG_FILE)
    except (OSError, ValueError) as error:
        print(f"Input error: {error}")
        return

    frequency = np.geomspace(f_min, f_max, points)
    angular_frequency = 2 * np.pi * frequency

    x_l = angular_frequency * inductance
    x_c = 1 / (angular_frequency * capacitance)
    impedance = np.sqrt(resistance**2 + (x_l - x_c) ** 2)
    phase_degrees = np.degrees(np.arctan2(x_l - x_c, resistance))
    impedance_2 = np.sqrt(resistance_2**2 + (x_l - x_c) ** 2)
    current = voltage / impedance
    current_2 = voltage / impedance_2

    resonant_frequency = 1 / (
        2 * math.pi * math.sqrt(inductance * capacitance)
    )
    quality_factor = math.sqrt(inductance / capacitance) / resistance
    bandwidth = resistance / (2 * math.pi * inductance)

    root = math.sqrt(resistance**2 + 4 * inductance / capacitance)
    lower_half_power = (root - resistance) / (
        4 * math.pi * inductance
    )
    upper_half_power = (root + resistance) / (
        4 * math.pi * inductance
    )

    fieldnames = [
        "frequency_Hz",
        "XL_ohms",
        "XC_ohms",
        "impedance_R1_ohms",
        "phase_R1_degrees",
        "current_R1_A",
        "impedance_R2_ohms",
        "current_R2_A",
    ]

    with open("rlc_results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for index in range(points):
            row = {
                "frequency_Hz": f"{frequency[index]:.8g}",
                "XL_ohms": f"{x_l[index]:.8g}",
                "XC_ohms": f"{x_c[index]:.8g}",
                "impedance_R1_ohms": f"{impedance[index]:.8g}",
                "phase_R1_degrees": f"{phase_degrees[index]:.8g}",
                "current_R1_A": f"{current[index]:.8g}",
                "impedance_R2_ohms": f"{impedance_2[index]:.8g}",
                "current_R2_A": f"{current_2[index]:.8g}",
            }

            writer.writerow(row)

    print(f"Resonant frequency: {resonant_frequency:.2f} Hz")
    print(f"Quality factor Q: {quality_factor:.3f}")
    print(f"Bandwidth: {bandwidth:.2f} Hz")
    print(f"Lower half-power frequency: {lower_half_power:.2f} Hz")
    print(f"Upper half-power frequency: {upper_half_power:.2f} Hz")
    print(
        f"Current graph compares R = {resistance:g} ohms and "
        f"R2 = {resistance_2:g} ohms at {voltage:g} V RMS."
    )
    print("Saved table: rlc_results.csv")

    plt.figure(figsize=(9, 5.5))
    plt.semilogx(frequency, impedance, label="Impedance |Z|")
    plt.axvline(
        resonant_frequency,
        color="red",
        linestyle="--",
        label=f"Resonance: {resonant_frequency:.1f} Hz",
    )
    plt.scatter(
        [resonant_frequency],
        [resistance],
        color="red",
        zorder=3,
        label=f"Minimum impedance: R = {resistance:g} ohms",
    )

    plt.xlabel("Frequency (Hz, logarithmic scale)")
    plt.ylabel("Impedance |Z| (ohms)")
    plt.title("Series RLC Impedance against Frequency")
    plt.grid(True, which="both", linestyle=":")
    plt.legend()
    plt.tight_layout()
    plt.savefig("impedance_plot.png", dpi=200)

    print("Saved graph: impedance_plot.png")

    plt.figure(figsize=(9, 5.5))
    plt.semilogx(
        frequency,
        current,
        label=f"Current, R = {resistance:g} ohms",
    )
    plt.semilogx(
        frequency,
        current_2,
        label=f"Current, R = {resistance_2:g} ohms",
    )
    plt.axvline(
        resonant_frequency,
        color="red",
        linestyle="--",
        label=f"Resonance: {resonant_frequency:.1f} Hz",
    )
    plt.xlabel("Frequency (Hz, logarithmic scale)")
    plt.ylabel("Current (A RMS)")
    plt.title("Series RLC Current against Frequency")
    plt.grid(True, which="both", linestyle=":")
    plt.legend()
    plt.tight_layout()
    plt.savefig("current_plot.png", dpi=200)
    print("Saved graph: current_plot.png")

    plt.show()


if __name__ == "__main__":
    main()
