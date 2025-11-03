class Expense:
    """Represents a single expense"""
    
    def __init__(self, amount, category, description):
        self.amount = amount
        self.category = category
        self.description = description
    
    def __str__(self):
        return f"{self.category}: £{self.amount:.2f} - {self.description}"


# Test the class
if __name__ == "__main__":
    test_expense = Expense(15.50, "Food", "Lunch at cafe")
    print(test_expense)