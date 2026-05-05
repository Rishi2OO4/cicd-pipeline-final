from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# 1. Dashboard Route
@app.route('/')
def dashboard():
    conn = get_db_connection()
    total = conn.execute('SELECT COUNT(*) FROM deployments').fetchone()[0]
    successful = conn.execute('SELECT COUNT(*) FROM deployments WHERE status = "Success"').fetchone()[0]
    failed = conn.execute('SELECT COUNT(*) FROM deployments WHERE status = "Failed"').fetchone()[0]
    conn.close()
    return render_template('dashboard.html', total=total, successful=successful, failed=failed)

# 2. Deployment History Route
@app.route('/deployments')
def deployments():
    conn = get_db_connection()
    deployments = conn.execute('SELECT * FROM deployments ORDER BY timestamp DESC').fetchall()
    conn.close()
    return render_template('deployments.html', deployments=deployments)

# 3. Add Deployment Route
@app.route('/add', methods=('GET', 'POST'))
def add_deployment():
    if request.method == 'POST':
        version = request.form['version']
        status = request.form['status']
        
        conn = get_db_connection()
        conn.execute('INSERT INTO deployments (version, status) VALUES (?, ?)', (version, status))
        conn.commit()
        conn.close()
        return redirect(url_for('dashboard'))
        
    return render_template('add.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
