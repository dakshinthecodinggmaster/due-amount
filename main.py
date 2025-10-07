def calculate_due_amount(bill_amount, amount_paid):
    due = bill_amount - amount_paid

    if due > 0:
        return f"Amount due: ${due:.2f}"
    elif due == 0:
        return "No due amount. The bill is fully paid."
    else:
        return f"Overpaid by ${abs(due):.2f}. Please issue a refund or credit."

# Example usage
bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid by the customer: "))

print(calculate_due_amount(bill, paid))
