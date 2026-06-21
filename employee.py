from database import connect



class EmployeeSystem:

    def add_employee(self,name,age,department,salary,position):
        db = connect()
        cursor = db.cursor()
        cursor.execute(

        """
        INSERT INTO employees
        (name,age,department,salary,position)

        VALUES(?,?,?,?,?)

        """,
        (name,age,department,salary,position))
        db.commit()
        db.close()
        print("Employee added")





    def view_employees(self):
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()

        for employee in employees:
            print(employee)
        db.close()



    def search_employee(self,name):
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM employees WHERE name=?",(name,))
        employee = cursor.fetchall()
        for e in employee:
            print(e)
        db.close()




    def update_salary(self,id,new_salary):
        db = connect()
        cursor = db.cursor()
        cursor.execute("UPDATE employees SET salary=? WHERE id=?",(new_salary,id))
        db.commit()
        db.close()
        print("Salary updated")


    def delete_employee(self,id):
        db = connect()
        cursor = db.cursor()
        cursor.execute("DELETE FROM employees WHERE id=?",(id,) )
        db.commit()
        db.close()
        print("Employee removed")