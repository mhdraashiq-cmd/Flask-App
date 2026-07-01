import os
from flask import Flask, render_template, request, redirect, url_for
from models import db, Details
from flask_migrate import Migrate

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']=os.environ.get('DATABASE_URL',
                                                     'mysql+pymysql://root:root@localhost/flask_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db.init_app(app)
migrate = Migrate(app,db)  #table structure

@app.route('/')
def home():
    return "Flask MYSQL App Connected!"

@app.route('/details/add', methods=['GET','post'])
def add_details():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        new_detail = Details(name=name, age=age)
        db.session.add(new_detail)
        db.session.commit()

        return redirect(url_for('list_details'))
        
    return render_template('add_details.html')

@app.route('/details/list')
def list_details():
    all_details = Details.query.all()
    return render_template('list_details.html',details=all_details)

@app.route('/details/edit/<int:id>', methods=['GET','POST'])
def edit_details(id):
    data=Details.query.get(id)

    if request.method == 'POST':
        data.name = request.form['name']
        data.age = request.form['age']

        db.session.commit()

        return redirect(url_for('list_details'))

    return render_template('edit_details.html',details=data)

@app.route('/details/delete/<int:id>')
def delete_details(id):

    data=Details.query.get(id)
    db.session.delete(data)
    db.session.commit()
    return redirect(url_for('list_details'))

if __name__=='__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)