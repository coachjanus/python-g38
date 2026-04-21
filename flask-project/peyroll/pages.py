# flask-project/peyroll/pages.py

from datetime import datetime
from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
from peyroll import db
from peyroll.models import Employee, Department, Role, Salary, Salary

bp = Blueprint("pages", __name__)

@bp.route("/")
def home():
    return render_template("pages/index.html")

@bp.route("/about")
def about():
    return render_template("pages/about.html")
 
@bp.route("/contact")
def contact():
    return render_template("pages/contact.html")

# --- Roles ---
@bp.route("/roles")
@login_required
def roles():
    roles = Role.query.all()
    return render_template("pages/roles.html", roles=roles)

@bp.route("/roles/create", methods=("GET", "POST"))
@login_required
def create_role():
    if request.method == "POST":
        role_name = request.form["role_name"]

        role = Role(role_name=role_name)
        db.session.add(role)
        db.session.commit()
        return redirect(url_for("pages.roles"))

    return render_template("pages/role_form.html", action="Create", role=None)

@bp.route("/roles/<int:id>/edit", methods=("GET", "POST"))
@login_required
def edit_role(id):
    role = db.session.get(Role, id)
    if request.method == "POST":
        role.role_name = request.form["role_name"]

        db.session.commit()
        return redirect(url_for("pages.roles"))

    return render_template("pages/role_form.html", action="Edit", role=role)

@bp.route("/roles/<int:id>/delete", methods=("POST",))
@login_required
def delete_role(id):
    role = db.session.get(Role, id)
    if role:
        db.session.delete(role)
        db.session.commit()
    return redirect(url_for("pages.roles"))

# --- Departments ---
@bp.route("/departments")
@login_required
def departments():
    departments = Department.query.all()
    return render_template("pages/departments.html", departments=departments)

@bp.route("/departments/create", methods=("GET", "POST"))
@login_required
def create_department():
    if request.method == "POST":
        name = request.form["name"]
        description = request.form["description"]

        department = Department(name=name, description=description)
        db.session.add(department)
        db.session.commit()
        return redirect(url_for("pages.departments"))

    return render_template("pages/department_form.html", action="Create", department=None)

@bp.route("/departments/<int:id>/edit", methods=("GET", "POST"))
@login_required
def edit_department(id):
    department = db.session.get(Department, id)
    if request.method == "POST":
        department.name = request.form["name"]
        department.description = request.form["description"]

        db.session.commit()
        return redirect(url_for("pages.departments"))

    return render_template("pages/department_form.html", action="Edit", department=department)

@bp.route("/departments/<int:id>/delete", methods=("POST",))
@login_required
def delete_department(id):
    department = db.session.get(Department, id)
    if department:
        db.session.delete(department)
        db.session.commit()
    return redirect(url_for("pages.departments"))

# --- Employees ---
@bp.route("/employees")
@login_required
def employees():
    employees = Employee.query.all()
    return render_template("pages/employees.html", employees=employees)

@bp.route("/employees/create", methods=("GET", "POST"))
@login_required
def create_employee():
    departments = Department.query.all()
    roles = Role.query.all()
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        department_id = request.form.get("department_id")
        role_id = request.form.get("role_id")
        position = request.form["position"]
        salary = request.form["salary"]

        employee = Employee(
            first_name=first_name,
            last_name=last_name,
            email=email,
            department_id=int(department_id) if department_id else None,
            role_id=int(role_id) if role_id else None,
            position=position,
            salary=float(salary) if salary else 0.0
        )
        db.session.add(employee)
        db.session.commit()
        return redirect(url_for("pages.employees"))

    return render_template("pages/employee_form.html", action="Create", employee=None, departments=departments, roles=roles)

@bp.route("/employees/<int:id>/edit", methods=("GET", "POST"))
@login_required
def edit_employee(id):
    employee = db.session.get(Employee, id)
    departments = Department.query.all()
    roles = Role.query.all()
    if request.method == "POST":
        employee.first_name = request.form["first_name"]
        employee.last_name = request.form["last_name"]
        employee.email = request.form["email"]
        
        department_id = request.form.get("department_id")
        employee.department_id = int(department_id) if department_id else None
        
        role_id = request.form.get("role_id")
        employee.role_id = int(role_id) if role_id else None
        
        employee.position = request.form["position"]
        employee.salary = float(request.form["salary"]) if request.form["salary"] else 0.0

        db.session.commit()
        return redirect(url_for("pages.employees"))

    return render_template("pages/employee_form.html", action="Edit", employee=employee, departments=departments, roles=roles)

@bp.route("/employees/<int:id>/delete", methods=("POST",))
@login_required
def delete_employee(id):
    employee = db.session.get(Employee, id)
    if employee:
        db.session.delete(employee)
        db.session.commit()
    return redirect(url_for("pages.employees"))

# --- Salaries ---
@bp.route("/salaries")
@login_required
def salaries():
    salaries = Salary.query.order_by(Salary.salary_date.desc()).all()
    return render_template("pages/salaries.html", salaries=salaries)

@bp.route("/salaries/create", methods=("GET", "POST"))
@login_required
def create_salary():
    employees = Employee.query.all()
    if request.method == "POST":
        employee_id = request.form["employee_id"]
        salary_date_str = request.form["salary_date"]
        bonus = request.form["bonus"]
        deduction = request.form["deduction"]
        hours_worked = request.form["hours_worked"]
        total_salary = request.form["total_salary"]

        salary = Salary(
            employee_id=int(employee_id),
            salary_date=datetime.strptime(salary_date_str, '%Y-%m-%d').date(),
            bonus=float(bonus) if bonus else 0.0,
            deduction=float(deduction) if deduction else 0.0,
            hours_worked=float(hours_worked) if hours_worked else 0.0,
            total_salary=float(total_salary) if total_salary else 0.0
        )
        db.session.add(salary)
        db.session.commit()
        return redirect(url_for("pages.salaries"))

    return render_template("pages/salary_form.html", action="Create", salary=None, employees=employees)

@bp.route("/salaries/<int:id>/edit", methods=("GET", "POST"))
@login_required
def edit_salary(id):
    salary = db.session.get(Salary, id)
    employees = Employee.query.all()
    if request.method == "POST":
        salary.employee_id = int(request.form["employee_id"])
        salary.salary_date = datetime.strptime(request.form["salary_date"], '%Y-%m-%d').date()
        salary.bonus = float(request.form["bonus"]) if request.form["bonus"] else 0.0
        salary.deduction = float(request.form["deduction"]) if request.form["deduction"] else 0.0
        salary.hours_worked = float(request.form["hours_worked"]) if request.form["hours_worked"] else 0.0
        salary.total_salary = float(request.form["total_salary"]) if request.form["total_salary"] else 0.0

        db.session.commit()
        return redirect(url_for("pages.salaries"))

    return render_template("pages/salary_form.html", action="Edit", salary=salary, employees=employees)

@bp.route("/salaries/<int:id>/delete", methods=("POST",))
@login_required
def delete_salary(id):
    salary = db.session.get(Salary, id)
    if salary:
        db.session.delete(salary)
        db.session.commit()
    return redirect(url_for("pages.salaries"))