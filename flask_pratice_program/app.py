from flask import Flask,render_template,request,flash,redirect,session
import sqlite3
conn = sqlite3.connect("expel.db", check_same_thread=False)

conn.execute("CREATE TABLE IF NOT EXISTS user(ID INTEGER PRIMARY KEY , email TEXT NOT NULL, password TEXT)")
cusor = conn.cursor()
app = Flask(__name__)
app.secret_key = "secret_key"

@app.route("/",methods=['GET','POST'])
def home():
    email = None
    password = None
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO user(email, password) VALUES(?, ?)",(email, password))
        conn.commit()
        flash("sign seccessfull","success")
    return render_template("index.html",uemail=email,upassword=password)

@app.route("/deshbod",methods=['GET','POST'])
def deshbod():
    if request.method == "POST":
        user_id = request.form.get("DELETE")
        if user_id:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM user WHERE ID = ?",(user_id,))
            conn.commit()
            flash("delete successfuly","success")
            print("delete successfuly")
            return redirect("/deshbod")
        else:
            flash("invalite 404","danger")
           
    # This allows us to access columns by name like user['email']
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()
    print(users)
    flash("welcome to deshbord","success")
    return render_template("desh.html", user_all = users)

@app.route("/delete",methods = ["GET","POST"])
def delete():
        if request.method == "POST":
            user_id = request.form.get("id")
            if user_id:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM user WHERE ID = ?",(user_id,))
                conn.commit()
                flash("delete successfully","success")
                return redirect("/")
            else:
                flash("this is not valie","warning")

        return render_template ("delete.html")
        
if __name__ == "__main__":
    app.run(debug=True)

'''projcet_maker_name = Alshay                                             
this for make login/sign up and deshboard'''
#                                                       Thank you