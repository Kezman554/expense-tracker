class Expense:
    """Represents a single expense"""
    
    def __init__(self, amount, category, description):
        self.amount = amount
        self.category = category
        self.description = description
    
    def __str__(self):
        return f"{self.category}: £{self.amount:.2f} - {self.description}"


class ExpenseTracker:
    """Manages a collection of expenses"""
    
    def __init__(self):
        self.expenses = []
    
    def add_expense(self, amount, category, description):
        expense = Expense(amount, category, description)
        self.expenses.append(expense)
        print(f"Added: {expense}")
    
    def show_all_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        
        print("\n--- All Expenses ---")
        for expense in self.expenses:
            print(expense)
    
    def get_total(self):
        total = sum(expense.amount for expense in self.expenses)
        return total


# Test the tracker
if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.add_expense(15.50, "Food", "Lunch")
    tracker.add_expense(45.00, "Transport", "Train ticket")
    tracker.show_all_expenses()
    print(f"\nTotal spent: £{tracker.get_total():.2f}")