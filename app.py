from flask import Flask, render_template, request, redirect, session, url_for ,flash
import mysql.connector
import os
app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Needed for session management

con = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", "Dipak@14102003"),
    database=os.getenv("DB_NAME", "dipakdb")
     ) 
# MySQL connection
# con = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Dipak@14102003",
#     database="dipakdb"
# )

# Dummy login user (replace with DB validation if needed)
admin_username = "admin"
admin_password = "admin123"


@app.route('/')
def home():
    if 'username' in session:
        return render_template('index.html')
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == admin_username and password == admin_password:
            session['username'] = username
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid Credentials")
    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))


@app.route('/add', methods=['GET', 'POST'])
def add_employee():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        Id = request.form['id']
        Name = request.form['name']
        Post = request.form['post']
        Salary = request.form['salary']
        Address = request.form['Address']
        Gender=request.form['Gender']
        Age=request.form['Age']

        cursor = con.cursor()
        cursor.execute("SELECT * FROM emp WHERE id=%s", (Id,))
        if cursor.fetchone():
            return "Employee already exists!"
        try:
            sql = "INSERT INTO emp (id, name, post, salary,address,gender,age) VALUES (%s, %s, %s, %s,%s,%s,%s)"
            cursor.execute(sql, (Id, Name, Post, Salary,Address,Gender,Age))
            con.commit()
            flash("Employee added successfully!", "success")
            return redirect('/employees')
        except mysql.connector.Error as err:
            return f"Error: {err}"
        finally:
            cursor.close()
    return render_template('add_employee.html')


@app.route('/employees')
def employees():
    if 'username' not in session:
        return redirect(url_for('login'))

    cursor = con.cursor()
    cursor.execute("SELECT * FROM emp")
    employees = cursor.fetchall()
    cursor.close()
    return render_template('employees.html', employees=employees)


@app.route('/search', methods=['GET', 'POST'])
def search():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        emp_id = request.form['emp_id']
        cursor = con.cursor()
        cursor.execute("SELECT * FROM emp WHERE id = %s", (emp_id,))
        employee = cursor.fetchone()
        cursor.close()
        if employee:
            return render_template('employee_detail.html', employee=employee)
        else:
            return render_template('employee_detail.html', employee=None, error="Employee not found")
    return render_template('employee_search.html')

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        username = request.form['username']
        # Normally you'd send an email or verify identity here
        return f"Password reset instructions sent to the registered email for user: {username}"
    return render_template('forgot_password.html')


@app.route('/promote_emp', methods=['GET', 'POST'])
def promote_employee():
    if request.method == 'POST':
        emp_id = request.form['emp_id']
        new_post = request.form['new_post']
        new_salary = request.form['new_salary']

        cursor = con.cursor()
        sql = "UPDATE emp SET post=%s, salary=%s WHERE id=%s"
        values = (new_post, new_salary, emp_id)
        cursor.execute(sql, values)
        con.commit()
        cursor.close()
        flash("Employee promoted successfully!", "success")
        return redirect('employees')
        
    return render_template('promote_emp.html')


@app.route('/delete_emp', methods=['GET', 'POST'])
def delete_employee():
    if request.method == 'POST':
        emp_id = request.form['emp_id']
        cursor = con.cursor()
        sql = "DELETE FROM emp WHERE id = %s"
        cursor.execute(sql, (emp_id,))
        con.commit()

        cursor.close()
        flash("Employee deleted successfully!", "success")
        redirect("employees")
    return render_template('delete_employee.html')

@app.route('/projects_2025', methods=['GET', 'POST'])
def project_2025():
    return render_template('project_2025.html')

if __name__ == '__main__':
    app.run(debug=True)
