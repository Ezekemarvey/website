from flask import Flask, request, render_template
import sqlite3  

app = Flask(__name__)  

# Ensure the table is created once at startup
conn = sqlite3.connect("employers.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS USEREMPLOYERS (
        id INTEGER PRIMARY KEY,
        title TEXT,
        company TEXT,
        name TEXT,
        email TEXT
    )
""")
conn.commit()
conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/post_job', methods=['POST'])
def post_job():
    title = request.form['job role']
    company = request.form['company']
    name = request.form['full name']
    email = request.form['email']  # Match the form input name

    conn = sqlite3.connect("employers.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO USEREMPLOYERS (job role, company, full name, email) VALUES (?, ?, ?, ?)",
        (title, company, name, email)
    )
    conn.commit()
    conn.close()

    return "Data submitted successfully"

if __name__ == '__main__':
    app.run(debug=True)


    
    # jobs.append('title': title, 'company': company, 'name': name 'email': email)
    # return redirect('/')

# @app.route('/apply/<int:job_id>', methods=['POST'])
# def apply(job_id):
#     name = request.form['name']
#     email = request.form['email']
#     resume = request.form['resume']
#     applications.append({ 'job_id': job_id, 'name': name, 'email': email, 'resume': resume })
    #  return redirect('/')

#      conn.commit()
#       conn.close()

#     return "Data submitted successfully"

# if __name__ == '__main__':
#     app.run(debug=True)
