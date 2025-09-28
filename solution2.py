class Employee:
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        self.emp_id = emp_id
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        """Calculate salary with overtime (1.5x rate for > 40 hours)."""
        if self.hours_worked <= 40:
            return self.hourly_rate * self.hours_worked
        else:
            overtime_hours = self.hours_worked - 40
            return (40 * self.hourly_rate) + (overtime_hours * self.hourly_rate * 1.5)

    def __str__(self):
        return f"ID: {self.emp_id}, Name: {self.name}, Salary: ${self.calculate_salary():.2f}"


class PayrollSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_payroll(self):
        print("\n--- Payroll Report ---")
        for emp in self.employees:
            print(emp)


# Example usage
if __name__ == "__main__":
    payroll = PayrollSystem()

    # Add some employees
    payroll.add_employee(Employee(1, "Alice", 20, 38))   # No overtime
    payroll.add_employee(Employee(2, "Bob", 22, 45))     # With overtime
    payroll.add_employee(Employee(3, "Charlie", 18, 50)) # More overtime

    # Display payroll
    payroll.display_payroll()
