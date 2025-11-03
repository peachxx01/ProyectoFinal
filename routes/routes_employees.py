from flask import Blueprint, render_template, redirect, flash, url_for, request
from models.db import db
from models.employees import Employee
routes_employees = Blueprint ('routes_employees', __name__, url_prefix='/employees')

@routes_employees.route('/')
def get_employees():
    employees=Employee.query.all()
    return render_template('employees.html', employees=employees)

@routes_employees.route('/delete/<int:employee_id>', methods= ['POST'])
def delete_employee(employee_id): 
    employee = Employee.query.get(employee_id)
    if employee is None:
        flash("El empleado no existe.", "error")
        return redirect(url_for('routes_employees.get_employees'))
    db.session.delete(employee)
    db.session.commit()
    return redirect(url_for('routes_employees.get_employees'))


#ACTUALIZAR
@routes_employees.route('/update/<int:employee_id>', methods=['GET'])
def edit_employee(employee_id):
    employee = Employee.query.get(employee_id)
    return render_template('edit_employee.html', employee=employee)

@routes_employees.route('/update/<int:employee_id>', methods= ['POST'])
def update_employee(employee_id):
    employee = Employee.query.get(employee_id)
    employee.name = request.form['name']
    employee.surname = request.form['surname']
    employee.email = request.form['email']
    employee.password = request.form['password']
    #employee.role = request.form['role']

    db.session.commit()

    return redirect(url_for('routes_employees.get_employees'))

@routes_employees.route('/create', methods= ['GET','POST'])
def create_employee():
    if request.method == 'POST':
        name = request.form['name']
        surname = request.form['surname']
        email = request.form['email']
        password = request.form['password']
        #role = request.form['role']

        #Verifica la existencia de un empleado por el email
        existing_employee = Employee.query.filter((Employee.email == email)).first()
        if existing_employee:
            flash("Ya existe un empleado con ese email.", "error")
            return redirect(url_for('routes_employees.create_employee'))

        # Si no existe, crea el nuevo empleado
        new_employee = Employee(name=name, surname=surname, email=email, password=password)
        db.session.add(new_employee)
        db.session.commit()
        flash("Empleado creado exitosamente.", "success")
        return redirect(url_for('routes_employees.get_employees'))

    return render_template('create_employee.html')
