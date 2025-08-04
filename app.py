from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('bugs.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bugs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            severity TEXT,
            status TEXT DEFAULT 'Open'
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def root():
    return redirect(url_for('home'))

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/bugs')
def index():
    conn = sqlite3.connect('bugs.db')
    bugs = conn.execute('SELECT * FROM bugs').fetchall()
    conn.close()
    return render_template('index.html', bugs=bugs)

@app.route('/add', methods=['GET', 'POST'])
def add_bug():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        severity = request.form['severity']
        conn = sqlite3.connect('bugs.db')
        conn.execute('INSERT INTO bugs (title, description, severity) VALUES (?, ?, ?)',
                     (title, description, severity))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add_bug.html')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_bug(id):
    conn = sqlite3.connect('bugs.db')
    bug = conn.execute('SELECT * FROM bugs WHERE id = ?', (id,)).fetchone()
    if request.method == 'POST':
        new_status = request.form['status']
        conn.execute('UPDATE bugs SET status = ? WHERE id = ?', (new_status, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    conn.close()
    return render_template('update_bug.html', bug=bug)

if __name__ == '__main__':
    app.run(debug=True)
