from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)

@app.route("/api/signup", methods=["POST"])
def signup():
    email = request.form["email"]
    phone = request.form["phone"]
    username = request.form["username"]
    dateofbirth = request.form["dateofbirth"]
    password = request.form["password"]
    country = request.form["country"]
    medicalinfo = request.form["medicalinfo"]
    medicalconditions = request.form["medicalcondition"]
    allergies = request.form["allergies"]
    previousillness = request.form["previousillness"]

    # create a connection to database
    connection = pymysql.connect(
        host="mysql-mwendwamartin.alwaysdata.net",
        user="root",
        password="modcom1234",
        database="mwendwamartin_heaithunit"
    )

    # create a cursor
    cursor = connection.cursor()

    # create sql statement to insert the data
    sql = "INSERT INTO users(email, phone, username, dateofbirth, password, country, medicalinfo, medicalcondition, allergies, previousillness) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

    # prepare data
    data = (email, phone, username, dateofbirth, password, country, medicalinfo, medicalconditions, allergies, previousillness)

    # execute and commit
    cursor.execute(sql, data)
    connection.commit()

    # close connection
    cursor.close()
    connection.close()

    return jsonify({"message": "User registered successfully"}), 201


if __name__ == "__main__":
    app.run(debug=True)
