# frontend/app.py
from flask import Flask, render_template, request, flash, redirect, url_for
import requests

app = Flask(__name__)
app.secret_key = "super_secret_lms_key" # Required for flash messages
BACKEND_URL = "http://127.0.0.1:8000/students/"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        student_data = {
            "name": request.form['name'],
            "email": request.form['email'],
            "password": request.form['password'],
            "course": request.form['course']
        }
        
        try:
            response = requests.post(BACKEND_URL, json=student_data)
            if response.status_code == 200:
                flash("Student enrolled successfully!", "success")
            else:
                # This catches Pydantic validation errors from FastAPI
                error_detail = response.json().get('detail', 'Validation Error')
                flash(f"Error: {error_detail}", "danger")
        except requests.exceptions.ConnectionError:
            flash("Backend server is offline. Please start FastAPI.", "danger")
            
        return redirect(url_for('index'))
        
    return render_template('index.html')

if __name__ == '__main__':
    app.run(port=5000, debug=True)