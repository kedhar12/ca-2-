def calculate_tax(*salaries):
    try:
        for salary in salaries:
            if not isinstance(salary, (int, float)):
                raise TypeError("Salary must be a numeric value.")
        taxes = list(map(lambda salary: salary * 0.10, salaries))
        print("Tax for each month:", taxes)
        return sum(taxes)

    except TypeError as e:
        print("TypeError:", e)

    except Exception as e:
        print("Error:", e)

total_tax = calculate_tax(30000, 35000, 40000, 45000)

if total_tax is not None:
    print("Total Tax:", total_tax)