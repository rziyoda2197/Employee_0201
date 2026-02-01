class Employee:
    def __init__(self, name: str, salary: int):
        self.name = name
        self.salary = salary

    def get_salary(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name: str, salary: int, bonus: int):
        super().__init__(name, salary)
        self.bonus = bonus

    def get_salary(self):
        return self.salary + self.bonus


class Developer(Employee):
    def __init__(self, name: str, salary: int, hours: int):
        super().__init__(name, salary)
        self.hours = hours

    def get_salary(self):
        return self.salary * self.hours


print(Manager("Ali", 5_000_000, 1_000_000).get_salary())
print(Developer("Vali", 100_000, 160).get_salary())
