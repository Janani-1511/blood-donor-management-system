from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
host="localhost",
user="root",
password="Janu@2006",
database="bloodbank"
)

cursor = db.cursor()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/donor", methods=["GET","POST"])
def donor():
    if request.method=="POST":
        name=request.form["name"]
        phone=request.form["phone"]
        blood=request.form["blood"]
        city=request.form["city"]
        district=request.form["district"]

        cursor.execute("INSERT INTO donor(name,phone,blood_group,city,district) VALUES(%s,%s,%s,%s,%s)",
        (name,phone,blood,city,district))
        db.commit()

    cursor.execute("SELECT * FROM donor")
    data=cursor.fetchall()

    return render_template("donor.html", donors=data)

@app.route("/delete_donor/<int:id>")
def delete_donor(id):
    cursor.execute("DELETE FROM donor WHERE id=%s",(id,))
    db.commit()
    return redirect("/donor")

@app.route("/hospital", methods=["GET","POST"])
def hospital():
    if request.method=="POST":
        hospital=request.form["hospital"]
        blood=request.form["blood"]
        units=request.form["units"]
        donor=request.form["donor"]
        phone=request.form["phone"]

        cursor.execute("INSERT INTO hospital(hospital_name,blood_group,blood_units,donor_name,phone) VALUES(%s,%s,%s,%s,%s)",
        (hospital,blood,units,donor,phone))
        db.commit()

        cursor.execute("INSERT INTO donation(donor_name,hospital_name,blood_group,blood_units) VALUES(%s,%s,%s,%s)",
        (donor,hospital,blood,units))
        db.commit()

    cursor.execute("SELECT * FROM hospital")
    data=cursor.fetchall()

    return render_template("hospital.html", hospitals=data)

@app.route("/donation")
def donation():
    cursor.execute("SELECT * FROM donation")
    data=cursor.fetchall()
    return render_template("donation.html", donations=data)

app.run(debug=True)