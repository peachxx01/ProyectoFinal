from flask import Flask, render_template
from models.db import db
from models.employees import Employee
from config.config import DATABASE_CONNECTION_URI
from routes.routes_employees import routes_employees
# Initialize Flask app

app = Flask(__name__)

#database configuration
app.config['SQLALCHEMY_DATABASE_URI']= DATABASE_CONNECTION_URI
app.config ['SQLALCHEMY_TRACK_MODIFICATIONS']=False
app.secret_key='secretkey'

#Register Blueprints 
app.register_blueprint(routes_employees)
db.init_app(app)

#Simple route (decoradores: funciones que llaman a otra funcion)
@app.route('/')
def home ():
    return render_template('main.html')

#create database tables before the first request
with app.app_context():
    db.drop_all()
    db.create_all()

#Run the app

if __name__ =='__main__': 
    app.run(debug=True)#Para no tener que estar levantando el servidor

