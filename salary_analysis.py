import numpy as np

# Employee Data
employees = np.array(["Ayo", "Bola", "Chinedu", "Dami", "Eniola"])
salaries = np.array([32000, 48000, 51000, 60000, 45000], dtype=float)

def apply_salary_raise(salaries):
    new_salaries = salaries.copy()
    new_salaries[new_salaries < 50000] *= 1.10
    new_salaries[new_salaries >= 50000] *= 1.05
    return new_salaries

def main():
    new_salaries = apply_salary_raise(salaries)

    print("SALARY REPORT")
    print("-" * 50)

    for name, old, new in zip(employees, salaries, new_salaries):
        print(f"{name:<10} Old: {old:>10.2f} | New: {new:>10.2f}")

    total_old = salaries.sum()
    total_new = new_salaries.sum()
    difference = total_new - total_old

    print("\nCOMPANY SUMMARY")
    print("-" * 50)
    print(f"Total Old Payroll: {total_old:,.2f}")
    print(f"Total New Payroll: {total_new:,.2f}")
    print(f"Total Increase Cost: {difference:,.2f}")

if __name__ == "__main__":
    main()
