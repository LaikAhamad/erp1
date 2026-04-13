from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3

app = Flask(__name__)

# ================= DATABASE =================
def init_db():
    conn = sqlite3.connect('erp.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            course TEXT,
            marks INTEGER
        )
    ''')

    conn.commit()
    conn.close()

# ================= CHATBOT =================
def chatbot_response(message):
    message = message.lower()

    if "hello" in message:
        return "Hello! How can I help you?"
    elif "admission" in message:
        return "Admission is open! Fill student form."
    elif "course" in message:
        return "We offer B.Tech, BCA, MCA."
    elif "fees" in message:
        return "Fees depends on course."
    else:
        return "Sorry, I didn't understand."

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json['message']
    reply = chatbot_response(user_msg)
    return jsonify({"reply": reply})

# ================= ROUTES =================

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/students')
def students():
    conn = sqlite3.connect('erp.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    conn.close()
    return render_template('students.html', students=data)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']
        marks = request.form['marks']

        conn = sqlite3.connect('erp.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name,email,course,marks) VALUES (?,?,?,?)",
                       (name, email, course, marks))
        conn.commit()
        conn.close()

        return redirect(url_for('students'))

    return render_template('add_student.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    conn = sqlite3.connect('erp.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        course = request.form['course']
        marks = request.form['marks']

        cursor.execute("UPDATE students SET name=?, email=?, course=?, marks=? WHERE id=?",
                       (name, email, course, marks, id))
        conn.commit()
        conn.close()
        return redirect(url_for('students'))

    cursor.execute("SELECT * FROM students WHERE id=?", (id,))
    student = cursor.fetchone()
    conn.close()

    return render_template('edit_student.html', student=student)

@app.route('/delete/<int:id>')
def delete_student(id):
    conn = sqlite3.connect('erp.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('students'))

# ================= RUN =================
if __name__ == '__main__':
    init_db()
    app.run(debug=True)