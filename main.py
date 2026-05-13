class Employee:
    # Class attributlar
    company_name = "Google"
    work_time = "09:00 - 18:00"

    # Constructor
    def __init__(self, fullname, salary, position, age):
        self.fullname = fullname
        self.salary = salary
        self.position = position
        self.age = age

    # Ishchi ma'lumotlarini chiqarish
    def show_employee(self):
        print(f"Fullname: {self.fullname}")
        print(f"Salary: ${self.salary}")
        print(f"Position: {self.position}")
        print(f"Age: {self.age}")
        print(f"Company: {Employee.company_name}")
        print(f"Work Time: {Employee.work_time}")
        print("-" * 30)

    # Maoshni oshirish
    def increase_salary(self, amount):
        self.salary += amount

    # Lavozimni o'zgartirish
    def change_position(self, new_position):
        self.position = new_position


# Objectlar yaratish
emp1 = Employee("Ali Valiyev", 1200, "Backend Developer", 25)
emp2 = Employee("Sardor Karimov", 1500, "Frontend Developer", 27)

# Dastlabki ma'lumotlar
print("Dastlabki ma'lumotlar:")
emp1.show_employee()
emp2.show_employee()

# Maosh va lavozimni o'zgartirish
emp1.increase_salary(300)
emp1.change_position("Senior Backend Developer")

emp2.increase_salary(500)
emp2.change_position("Team Lead")

# Yangilangan ma'lumotlar
print("Yangilangan ma'lumotlar:")
emp1.show_employee()
emp2.show_employee()
