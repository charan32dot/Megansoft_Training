company = "google"

def department():
    department_name = "AI"
    print(department_name)

    def employee():
        global employee_name
        employee_name = "charan"
        print(employee_name)
        print(len(employee_name))

    employee()

department()

print(company)
