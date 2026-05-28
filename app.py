from flask import Flask, render_template, request, redirect, session
import os

app = Flask(__name__)

# Secret Key
app.secret_key = "secret123"

# Upload Folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Store Bill Data
bill_data = []

# Login Credentials
USERNAME = "admin"
PASSWORD = "1234"


# ---------------- LOGIN PAGE ----------------

@app.route('/')
def login():
    return render_template('login.html')


# ---------------- LOGIN CHECK ----------------

@app.route('/login', methods=['POST'])
def do_login():

    username = request.form['username']
    password = request.form['password']

    if username == USERNAME and password == PASSWORD:

        session['user'] = username

        return redirect('/bill')

    return "Invalid Username or Password"


# ---------------- BILL PAGE ----------------

@app.route('/bill')
def bill():

    # Check if user logged in
    if 'user' not in session:
        return redirect('/')

    # Open Electricity Bill Page
    return render_template('index.html', data=bill_data)


# ---------------- SUBMIT BILL ----------------

@app.route('/submit', methods=['POST'])
def submit():

    # Check Login
    if 'user' not in session:
        return redirect('/')

    # Get Form Data
    customer_id = request.form['customer_id']
    name = request.form['name']
    phone = request.form['phone']
    address = request.form['address']
    units = int(request.form['units'])

    # Get Image
    image = request.files['image']

    # Save Image
    image_path = os.path.join(app.config['UPLOAD_FOLDER'], image.filename)

    image.save(image_path)

    # Bill Calculation
    bill_amount = units * 5

    if bill_amount > 1000:
        status = "High Bill"
    else:
        status = "Normal"

    # Save Data
    bill_data.append({
        'customer_id': customer_id,
        'name': name,
        'phone': phone,
        'address': address,
        'units': units,
        'bill': bill_amount,
        'status': status,
        'image': image.filename
    })

    return redirect('/bill')


# ---------------- LOGOUT ----------------

@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/')


# ---------------- RUN APP ----------------

if __name__ == '__main__':
    app.run(debug=True)