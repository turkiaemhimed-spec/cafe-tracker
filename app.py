from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('cafe.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS drinks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cafe TEXT NOT NULL,
                    name TEXT NOT NULL,
                    milk TEXT,
                    shots INTEGER,
                    price REAL
                )''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = sqlite3.connect('cafe.db')
    c = conn.cursor()
    
    if request.method == 'POST':
        cafe = request.form['cafe'].strip()
        name = request.form['name'].strip()
        milk = request.form['milk'].strip() or 'Regular'
        shots = int(request.form['shots'])
        price = float(request.form['price'])
        c.execute("INSERT INTO drinks (cafe, name, milk, shots, price) VALUES (?, ?, ?, ?, ?)",
                  (cafe, name, milk, shots, price))
        conn.commit()
        conn.close()
        return redirect('/')

    cafe_filter = request.args.get('cafe', '')
    c.execute("SELECT DISTINCT cafe FROM drinks")
    cafes = [row[0] for row in c.fetchall()]

    if cafe_filter:
        c.execute("SELECT * FROM drinks WHERE cafe = ? ORDER BY id DESC", (cafe_filter,))
    else:
        c.execute("SELECT * FROM drinks ORDER BY id DESC")
    
    drinks = c.fetchall()
    conn.close()

    total_drinks = len(drinks)
    avg_price = round(sum(d[5] for d in drinks) / total_drinks, 2) if total_drinks > 0 else 0
    total_caffeine = sum(d[4] * 63 for d in drinks)

    return render_template('index.html', drinks=drinks, cafes=cafes, 
                           selected_cafe=cafe_filter, avg_price=avg_price, 
                           total_caffeine=total_caffeine, total_drinks=total_drinks)

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = sqlite3.connect('cafe.db')
    c = conn.cursor()
    c.execute("DELETE FROM drinks WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = sqlite3.connect('cafe.db')
    c = conn.cursor()
    
    if request.method == 'POST':
        cafe = request.form['cafe'].strip()
        name = request.form['name'].strip()
        milk = request.form['milk'].strip() or 'Regular'
        shots = int(request.form['shots'])
        price = float(request.form['price'])
        c.execute("UPDATE drinks SET cafe=?, name=?, milk=?, shots=?, price=? WHERE id=?",
                  (cafe, name, milk, shots, price, id))
        conn.commit()
        conn.close()
        return redirect('/')

    c.execute("SELECT * FROM drinks WHERE id = ?", (id,))
    drink = c.fetchone()
    conn.close()
    return render_template('edit.html', drink=drink)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
