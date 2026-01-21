from flask import Flask,render_template,request,redirect,url_for
from flask_mysqldb import MySQL



app = Flask(__name__)

app.config["MYSQL_HOST"] = "Localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "Dharshan@2005"
app.config["MYSQL_DB"] = "student_Flask"
# app.config["MYSQL_PORT"] = "3306"
app.config["MYSQL_CURSORCLASS"] = "DictCursor"

mysql = MySQL(app)


@app.route("/home")
def homepage():

    return render_template("home.html")



@app.route("/contact")
def contactpage():

    return render_template("contact.html")

@app.route("/about")
def Aboutpage():

    return render_template("about.html")


# app = Flask(__name__)


@app.route('/display')
def display():
    con = mysql.connection.cursor()

    sql = "Select * from student_data"

    con.execute(sql)
    res = con.fetchall()


    return render_template("studisplay.html",a = res)


@app.route("/Addstudent",methods=["GET","POST"])
def addstudent():
    con=mysql.connection.cursor()
    if request.method=="POST":
        
        stu_name=request.form["Stu_name"]
        age=request.form["age"]
        address=request.form["address"]

        sql="INSERT INTO student_data (STUDENT_NAME,STUDENT_AGE,Address) values (%s,%s,%s) "
        con.execute(sql,[stu_name,age,address])
        mysql.connection.commit()
        con.close()
        return redirect(url_for("display"))
    return render_template("addstudent.html")


@app.route("/updateStudent/<int:id>", methods = ["GET","POST"])
def updateStudent(id):
    con = mysql.connection.cursor()
    if request.method == "POST":
        stu_name = request.form["Stu_name"]
        age = request.form ["age"]
        address = request.form["address"]

        sql = "update student_data set STUDENT_NAME = %s, STUDENT_AGE = %s, Address = %s where ID= %s"
        con.execute(sql,[stu_name,age,address,id])
        mysql.connection.commit()
        return redirect(url_for("display"))
    
    sql = "SELECT * FROM student_data WHERE ID = %s"
    con.execute(sql,[id])
    res = con.fetchone()
    
    return render_template("updatestudent.html",a = res)

@app.route("/Delete/<int:id>")
def deletestudent(id):
    con=mysql.connection.cursor()
    sql="Delete from student_data where ID = %s"

    con.execute(sql,[id])
    mysql.connection.commit()
    return redirect(url_for("display"))

    

# if __name__ == "__main__":
#     app.run(debug=True)