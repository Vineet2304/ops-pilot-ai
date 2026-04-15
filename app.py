from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Simple in-memory storage
users = []

@app.route('/')
def home():
    return render_template('index.html', users=users)

@app.route('/create-user', methods=['GET', 'POST'])
def create_user():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']

        users.append({'name': name, 'email': email})

        return f"✅ User '{name}' created successfully! <br><br><a href='/'>Go Back</a>"

    return render_template('create_user.html')

@app.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    if request.method == 'POST':
        email = request.form['email']

        return f"🔐 Password reset link sent to {email} <br><br><a href='/'>Go Back</a>"

    return render_template('reset_password.html')


if __name__ == '__main__':
    app.run(debug=True)