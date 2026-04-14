from flask import Flask, render_template, request, flash, redirect, url_for, session
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "super-secret-key-135"


users_db = {
    "admin@coffee.pl": {"name": "Admin", "password": "123", "points": 999, "address": "Rynek 1"},
}

@app.context_processor
def inject_now():
    return {'current_year': datetime.utcnow().year}

@app.route('/')
def home():
    return render_template('index.html', title="Strona Główna")

@app.route('/menu')
def menu():
    coffees = [
        {"name": "Flat White", "desc": "Podwójne espresso i mleko.", "price": 18, "img": "https://images.unsplash.com/photo-1576092762791-dd9e2220abd1?w=500"},
        {"name": "Cappuccino", "desc": "Klasyka z pianką.", "price": 16, "img": "https://images.unsplash.com/photo-1572442388796-11668a67e53d?w=500"}
    ]
    savory = [
        {"name": "Bajgiel z łososiem", "desc": "Łosoś i serek.", "price": 26, "img": "https://images.unsplash.com/photo-1621245037233-2bf9b8896016?w=500"},
        {"name": "Kanapka Pastrami", "desc": "Mięso i musztarda.", "price": 29, "img": "https://images.unsplash.com/photo-1628198755604-0ee06180630f?w=500"}
    ]
    return render_template('menu.html', coffees=coffees, savory=savory)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        name = request.form.get('name')
        password = request.form.get('password')
        address = request.form.get('address')
        
        if email in users_db:
            flash("Email już istnieje!", "danger")
        else:
            users_db[email] = {"name": name, "password": password, "points": 0, "address": address}
            flash("Konto utworzone! Zaloguj się.", "success")
            return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = users_db.get(email)
        if user and user['password'] == password:
            session['user_email'] = email
            return redirect(url_for('profile'))
        flash("Błędny email lub hasło!", "danger")
    return render_template('login.html')

@app.route('/profile')
def profile():
    if 'user_email' not in session:
        return redirect(url_for('login'))
    user = users_db[session['user_email']]
    return render_template('profile.html', user=user)

@app.route('/logout')
def logout():
    session.pop('user_email', None)
    return redirect(url_for('home'))

@app.route('/checkout')
def checkout(): return render_template('checkout.html')

@app.route('/szkolenia')
def szkolenia(): return render_template('szkolenia.html')

@app.route('/contact')
def contact(): return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)