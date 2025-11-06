from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


accounts = {}

@app.route("/")
def home():
    return render_template("registration.html")

# Create page
@app.route("/create", methods=["POST"])
def create_account():
    acc_no = request.form["acc_no"]
    name = request.form["name"]
    balance = int(request.form["balance"])

    accounts[acc_no] = {"name": name, "balance": balance}
    return redirect(url_for("dashboard", acc_no=acc_no))

# dashboard page
@app.route("/dashboard/<acc_no>")
def dashboard(acc_no):
    data = accounts[acc_no]
    return render_template("dashboard.html", acc_no=acc_no, data=data)

# Deposit amount
@app.route("/deposit/<acc_no>", methods=["POST"])
def deposit(acc_no):
    amount = int(request.form["amount"])
    accounts[acc_no]["balance"] += amount
    return redirect(url_for("dashboard", acc_no=acc_no))

# withdraw amount
@app.route("/withdraw/<acc_no>",methods=["post"])
def withdraw(acc_no):
    amount = int(request.form["amount"])
    accounts[acc_no]["balance"] -=amount
    return redirect(url_for("dashboard",acc_no=acc_no))

#delete account
@app.route("/delete/<acc_no>")
def delete(acc_no):
    accounts.pop(acc_no)
    return redirect("/")

if __name__=="__main__":
    app.run(debug=True)