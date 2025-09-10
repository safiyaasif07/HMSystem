from flask import Flask, request, redirect, render_template
import sqlite3

app = Flask(__name__)

# Initialize Database
def init_db():
    conn = sqlite3.connect("hotel.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS bookings
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  customer_name TEXT,
                  room_number TEXT,
                  check_in TEXT,
                  check_out TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Home Page → Show All Bookings
@app.route("/")
def index():
    conn = sqlite3.connect("hotel.db")
    c = conn.cursor()
    c.execute("SELECT * FROM bookings")
    data = c.fetchall()
    conn.close()
    return render_template("base.html", bookings=data)

# Add Booking
@app.route("/add", methods=["POST"])
def add_booking():
    name = request.form["name"]
    room = request.form["room"]
    checkin = request.form["checkin"]
    checkout = request.form["checkout"]

    conn = sqlite3.connect("hotel.db")
    c = conn.cursor()
    c.execute("INSERT INTO bookings (customer_name, room_number, check_in, check_out) VALUES (?,?,?,?)",
              (name, room, checkin, checkout))
    conn.commit()
    conn.close()
    return redirect("/")

# Update Booking
@app.route("/update/<int:id>", methods=["POST"])
def update_booking(id):
    name = request.form["name"]
    room = request.form["room"]
    checkin = request.form["checkin"]
    checkout = request.form["checkout"]

    conn = sqlite3.connect("hotel.db")
    c = conn.cursor()
    c.execute("UPDATE bookings SET customer_name=?, room_number=?, check_in=?, check_out=? WHERE id=?",
              (name, room, checkin, checkout, id))
    conn.commit()
    conn.close()
    return redirect("/")

# Delete Booking
@app.route("/delete/<int:id>")
def delete_booking(id):
    conn = sqlite3.connect("hotel.db")
    c = conn.cursor()
    c.execute("DELETE FROM bookings WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)