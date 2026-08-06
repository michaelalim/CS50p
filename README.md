# Amortization Table Generator - Kel Alim

#### Video Demo:  https://youtu.be/wd-GPF4z--M
#### Description:

 simple Python program that generates an amortization table for installment payments using a **monthly add-on interest rate with compounding**. It also includes automated tests using **pytest** and an option to export the amortization table to a **CSV file**.

- Accepts principal amount, monthly add-on interest rate, and loan term in years
- Computes the **future value** of the loan
- Computes the **monthly amortization**
- Displays a detailed amortization breakdown:
  - Principal amortization
  - Interest
  - Total payable
  - Remaining balance
- Exports the amortization table to `amortization.csv`
- Includes unit tests using `pytest`

## Requirements

- Python 3.10 or later
- pytest

Install pytest:

```bash
pip install pytest
```

## How to Run

Run the main program:

```bash
python project.py
```

Example input:

```text
Principal: 1000
Add-on rate (in percent): 1%
Years: 1
```

---

## Example Output

```text
Total payable due including interest: 1,126.83

Amortization Table for Principal Amount of 1,000.00,
with a monthly add-on rate of 0.01 to be paid for 1 years

Principal: 82.63, Interest: 11.27, Total payable: 93.90, Balance: 1,032.93
Principal: 83.56, Interest: 10.33, Total payable: 93.90, Balance: 939.03
...
```

---

## CSV Export

After displaying the amortization table, the program will ask:

```text
You want a csv version? (Yes or No)
```

If you answer **Yes**, a file named `amortization.csv` will be created in the current directory.

---

## Notes

- The program expects the interest rate to include the percent symbol (e.g., `1%`, `12%`).
- Negative rates and invalid formats will raise a `ValueError`.
- This project is intended for educational and decision-making purposes and may differ from actual bank amortization methods.

---

## Author

**Michael Jason P. Alim**
