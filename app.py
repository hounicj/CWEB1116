from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
app.secret_key = 'top-secret'
@app.route('/')
def index():
    return redirect(url_for('profile'))
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if request.method == 'POST':
        like = request.form.get('name', '').strip()
        quan = request.form.get('quan', '').strip()
        comments = request.form.get('comments', '').strip()
        place = request.form.get('place', '').strip()
        accommodations = request.form.get('accommodations')
        return render_template(
            'burgerSuccess.html',
            like=like,
            quan=quan,
            comments=comments,
            place=place,
            accommodations=accommodations,
    )    
    return render_template('burgerForm.html')
    
    
    
    
    
    
    
    
   
    
        