import sys, csv


def main():
    print(welcome())
    principal, add_on_rate, years = get_details()
    num = years * 12
    # remove % and convert to int

    # p_amort = principal amortization
    # i_amort = interest amortization
    # t_amort = total amortization
    monthly = monthly_amortization(principal, add_on_rate, num)

    print(
        f"Amortization Table for Principal Amount of {principal:,.2f}, with a monthly add-on rate of {add_on_rate} to be paid for {years} years"
    )

    total_face = future_value(principal, add_on_rate, num)

    for year in range(num):
        current_p, current_i = breakdown(
            monthly, total_face - (monthly * year), add_on_rate
        )
        print(
            f"Principal: {current_p:,.2f}, Interest: {current_i:,.2f}, Total payable: {(current_p + current_i):,.2f}, Balance: {((total_face - (monthly * year)) - (current_p + current_i)):,.2f}"
        )

    while True:
        try:
            is_csv = input("You want a csv version? (Yes or No) ").strip().lower()
            if is_csv not in ("yes", "no"):
                raise ValueError("Answer either Yes or No")
            is_csv = is_csv == "yes"  # now it's an actual bool
            if is_csv == True:
                try:
                    with open("amortization.csv", "w") as table:
                        writer = csv.DictWriter(
                            table,
                            fieldnames=[
                                "Principal_Amortization",
                                "Interest",
                                "Total_Payable",
                                "Balance",
                            ],
                        )
                        writer.writeheader()
                        for year in range(num):
                            writer.writerow(
                                {
                                    "Principal_Amortization": f"{current_p:,.2f}",
                                    "Interest": f"{current_i:,.2f}",
                                    "Total_Payable": f"{current_p + current_i:,.2f}",
                                    "Balance": f"{(total_face - (monthly * year)) - (current_p + current_i):,.2f}",
                                }
                            )
                        print("CSV file created with filename amortization.csv")
                except ValueError:
                    pass
            else:
                sys.exit("Thank you for using this program.")
            break
        except ValueError:
            continue
        except EOFError:
            continue
        except KeyboardInterrupt:
            sys.exit()


def get_details():
    try:
        p = int(input("Principal: "))
        a = to_decimal(input("Add-on rate (in percent): "))
        y = int(input("Years: "))
        return p, a, y
    except ValueError:
        sys.exit("Invalid input")


def to_decimal(percent):
    if "%" not in percent:
        raise ValueError("Invalid input")
    if "-" in percent:
        raise ValueError("Invalid input")
    num = float(percent.replace("%", ""))
    return num / 100


def monthly_amortization(base, interest, payments):
    return (base * (1 + interest) ** payments) / payments


def future_value(base, r, n):
    print(f"Total payable due including interest: {(base * ((1 + r) ** n)):,.2f}")
    return base * ((1 + r) ** n)


def breakdown(monthly, balance, interest):
    return (
        (monthly - balance * interest, balance * interest)
        if (balance * interest) >= 0
        else (balance, 0)
    )


def welcome():
    return f"================================================\n\nHi, user!\n\nWe’ll help you create an amortization table that can serve as your decision-making tool when comparing installment options from different shops and providers.\n\nWhether you’re planning to purchase a car, phone, appliance, or other big-ticket item, you can use this tool to see how much you’ll need to pay over time and compare different payment options with ease.\n\nMay it  be different installment options for car, phone, or the likes!\nTo get started, we’ll just need a few details, such as: principal amount of the product, interest rate, years allowed, etc.\n\nLet’s find the installment option that works best for you!\n\n================================================\n"


if __name__ == "__main__":
    main()
