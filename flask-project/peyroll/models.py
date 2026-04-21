from peyroll import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
# 
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=True)
    
    # Relationship with employees
    employees = db.relationship('Employee', backref='dept', lazy=True)

    def __repr__(self):
        return f'<Department {self.name}>'

class Role(db.Model):
    role_id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(100), nullable=False, unique=True)
    
    # Relationship with employees
    employees = db.relationship('Employee', backref='role', lazy=True)

    def __repr__(self):
        return f'<Role {self.role_name}>'

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'), nullable=True)
    role_id = db.Column(db.Integer, db.ForeignKey('role.role_id'), nullable=True)
    position = db.Column(db.String(50), nullable=True)
    salary = db.Column(db.Float, nullable=False) # Base salary
    
    # Relationship with salaries
    salaries = db.relationship('Salary', backref='employee', lazy=True)

class Salary(db.Model):
    salary_id = db.Column(db.Integer, primary_key=True)
    salary_date = db.Column(db.Date, nullable=False)
    bonus = db.Column(db.Float, nullable=True, default=0.0)
    deduction = db.Column(db.Float, nullable=True, default=0.0)
    hours_worked = db.Column(db.Float, nullable=True, default=0.0)
    total_salary = db.Column(db.Float, nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)

    def __repr__(self):
        return f'<Salary {self.salary_id} for Employee {self.employee_id}>'

    def __repr__(self):
        return f'<Employee {self.first_name} {self.last_name}>'
