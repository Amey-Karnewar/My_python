from datetime import date

def calculate_age(birth_year):
    current_year = date.today().year
    age=current_year-birth_year
    return age
def rupees_to_dollars(salary_rupees):
    dollar_rate=92
    salary_dollars=salary_rupees/dollar_rate
    return salary_dollars
birth_year=int(input("enter birth year of employee: "))
salary_rupees=float(input("enter salary in rupees: "))

age=calculate_age(birth_year)
salary_dollars=rupees_to_dollars(salary_rupees)

print("employee age: ", age,"years")
print("salary in dollars: ", salary_dollars)
        
                           
