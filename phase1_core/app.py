from flask import Flask, render_template, request, redirect, flash   # Flask modules import kar rahe hain

import sqlite3   # SQLite database import kar rahe hain



app = Flask(__name__)   # Flask application create kar rahe hain

app.secret_key = "machine_secret_key"   # Flash messages ke liye secret key



# ---------------- DATABASE CONNECTION ----------------

conn = sqlite3.connect('database.db', check_same_thread=False)   # Database se connect kar rahe hain

cursor = conn.cursor()   # Database commands execute karne ke liye cursor bana rahe hain



# ---------------- TABLE CREATE ----------------

cursor.execute('''

CREATE TABLE IF NOT EXISTS machines (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    machine_id TEXT,

    machine_name TEXT,

    model_number TEXT,

    arrival_date TEXT,

    problem TEXT,

    status TEXT

)

''')

conn.commit()   # Database changes permanently save kar rahe hain





# ---------------- HOME PAGE ROUTE ----------------

@app.route('/machines')   # Home page route
def machines():

    return render_template("index.html")





# ---------------- ADD MACHINE ROUTE ----------------

@app.route('/add-machine', methods=['GET', 'POST'])   # Add machine page aur form submit handle karega
def add_machine():

    if request.method == 'POST':


        machine_id = request.form['machine_id']

        machine_name = request.form['machine_name']

        model_number = request.form['model_number']

        arrival_date = request.form['arrival_date']

        problem = request.form['problem']

        status = request.form['status']



        cursor.execute('''

        INSERT INTO machines (

            machine_id,
            machine_name,
            model_number,
            arrival_date,
            problem,
            status

        )

        VALUES (?, ?, ?, ?, ?, ?)

        ''', (

            machine_id,
            machine_name,
            model_number,
            arrival_date,
            problem,
            status

        ))


        conn.commit()   # Data database me save kar rahe hain


        flash("Machine Added Successfully 🚀")   # Success message show kar rahe hain


        return redirect('/add-machine')   # Same page par redirect kar rahe hain


    return render_template("add_machine.html")





# ---------------- VIEW MACHINES ROUTE ----------------

@app.route('/view-machines')   # View machines page route
def view_machines():

    cursor.execute("SELECT * FROM machines")   # Database se saara machine data fetch kar rahe hain

    machines = cursor.fetchall()   # Data variable me store kar rahe hain

    return render_template("view_machines.html", machines=machines)





# ---------------- DELETE MACHINE ROUTE ----------------

@app.route('/delete-machine/<int:id>')   # Delete machine route
def delete_machine(id):

    cursor.execute(

        "DELETE FROM machines WHERE id = ?",

        (id,)

    )   # Matching ID wali machine delete kar rahe hain


    conn.commit()   # Changes permanently save kar rahe hain


    flash("Machine Deleted Successfully ❌")   # Delete success message


    return redirect('/view-machines')   # View page par redirect





# ---------------- UPDATE MACHINE ROUTE ----------------

@app.route('/update-machine/<int:id>', methods=['GET', 'POST'])   # Update machine route
def update_machine(id):


    if request.method == 'POST':


        machine_id = request.form['machine_id']

        machine_name = request.form['machine_name']

        model_number = request.form['model_number']

        arrival_date = request.form['arrival_date']

        problem = request.form['problem']

        status = request.form['status']



        cursor.execute('''

        UPDATE machines

        SET

            machine_id = ?,
            machine_name = ?,
            model_number = ?,
            arrival_date = ?,
            problem = ?,
            status = ?

        WHERE id = ?

        ''', (

            machine_id,
            machine_name,
            model_number,
            arrival_date,
            problem,
            status,
            id

        ))


        conn.commit()   # Updated data save kar rahe hain


        flash("Machine Updated Successfully ✏️")   # Update success message


        return redirect('/view-machines')



    cursor.execute(

        "SELECT * FROM machines WHERE id = ?",

        (id,)

    )


    machine = cursor.fetchone()   # Single machine data fetch kar rahe hain


    return render_template(

        "update_machine.html",

        machine=machine

    )





# ---------------- SERVER RUN ----------------

import os

if __name__ == '__main__':

    port = int(os.environ.get("PORT", 5000))

    app.run(host="0.0.0.0", port=port)