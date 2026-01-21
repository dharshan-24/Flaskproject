from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy



app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employeedata.db"
app.config["SQLALCHEMY_TRACK_MODIFICATION"] = False

db=SQLAlchemy(app)

class Employee(db.Model):
       id=db.Column(db.Integer,primary_key=True)
       name=db.Column(db.String(100) ,nullable=False)
       email=db.Column(db.String(100) ,nullable=False,unique=True)

with app.app_context():
       db.create_all()



@app.route("/employee",methods=["POST"])
def create_emp():  
       emp=request.get_json()
       res=Employee(id=emp["id"],name=emp["name"],email=emp["email"])
       db.session.add(res)
       db.session.commit()

       return jsonify({"message":"your data has been stored successfully"})


if __name__ == "__main__":
       app.run(debug=True)

 

