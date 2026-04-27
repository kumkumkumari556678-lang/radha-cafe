# ============================================================
#  ☕  RADHA CAFE — Main Flask Application
# ============================================================
#
#  HOW TO RUN:
#    1. pip install flask
#    2. python app.py
#    3. Open http://127.0.0.1:5000 in your browser
#
# ============================================================

from flask import Flask, render_template, request, redirect, url_for, flash

# Create the Flask app instance
app = Flask(__name__)

# Secret key is required to use Flask's flash messaging system
app.secret_key = "radha_cafe_2025_secret"


# ============================================================
#  SAMPLE DATA  (replaces a database for this beginner project)
# ============================================================

# Coffee items shown on the Home page
menu_items = [
    {
        "name":  "Masala Latte",
        "desc":  "Espresso blended with warm spiced milk — cardamom, cinnamon & ginger.",
        "price": "₹180",
        "emoji": "☕",
        "badge": "Bestseller",
    },
    {
        "name":  "Filter Kaapi",
        "desc":  "Authentic South Indian drip coffee, slow-brewed with frothy milk.",
        "price": "₹120",
        "emoji": "🫗",
        "badge": "Classic",
    },
    {
        "name":  "Saffron Cappuccino",
        "desc":  "Rich espresso with saffron-kissed micro-foam and cardamom dust.",
        "price": "₹220",
        "emoji": "🫧",
        "badge": "Signature",
    },
    {
        "name":  "Cold Brew Mocha",
        "desc":  "18-hour cold-steeped Arabica with dark chocolate and a hint of chilli.",
        "price": "₹260",
        "emoji": "🧊",
        "badge": "New",
    },
]

# Customer reviews shown on the Home page
reviews = [
    {
        "name":  "Priya Sharma",
        "city":  "Mumbai",
        "stars": 5,
        "text":  "The Masala Latte here is unlike anything I've had. The spice balance is absolutely perfect — I come every weekend!",
    },
    {
        "name":  "Arjun Mehta",
        "city":  "Pune",
        "stars": 5,
        "text":  "Radha Cafe has the most authentic Filter Kaapi outside Chennai. The ambience feels like a heritage home — warm and soulful.",
    },
    {
        "name":  "Sneha Iyer",
        "city":  "Bengaluru",
        "stars": 4,
        "text":  "The Saffron Cappuccino blew my mind. Beautiful interiors, gentle music, and staff who genuinely care about your experience.",
    },
    {
        "name":  "Rohan Das",
        "city":  "Delhi",
        "stars": 5,
        "text":  "Booked a table for our anniversary — the team went above and beyond. Best café experience I've had in years!",
    },
]

# Blog posts shown on the Blog page
blog_posts = [
    {
        "id":       1,
        "title":    "The Secret Behind a Perfect Masala Chai",
        "date":     "April 14, 2025",
        "author":   "Chef Radha",
        "category": "Recipes",
        "excerpt":  "The magic of masala chai lies not just in spices but in patience — how long you let ginger bloom and cardamom crack open its soul.",
        "emoji":    "🍵",
        "read_time":"5 min",
    },
    {
        "id":       2,
        "title":    "South Indian Filter Coffee: A Morning Ritual",
        "date":     "April 2, 2025",
        "author":   "Kiran Nair",
        "category": "Culture",
        "excerpt":  "In Tamil Nadu, filter kaapi is not a drink — it is a ceremony. We trace its roots from the brass tumbler to the modern café counter.",
        "emoji":    "☕",
        "read_time":"7 min",
    },
    {
        "id":       3,
        "title":    "Cold Brew: Why Slow Coffee Wins",
        "date":     "March 22, 2025",
        "author":   "Chef Radha",
        "category": "Brewing",
        "excerpt":  "Cold brew takes 18 hours but rewards you with a smooth, low-acid cup unlike anything a quick shot can offer.",
        "emoji":    "🧊",
        "read_time":"4 min",
    },
    {
        "id":       4,
        "title":    "Building Your Home Café Corner",
        "date":     "March 10, 2025",
        "author":   "Priya Anand",
        "category": "Lifestyle",
        "excerpt":  "You don't need a commercial machine for great coffee at home. Our guide to a cosy brew corner on any budget.",
        "emoji":    "🏡",
        "read_time":"6 min",
    },
]


# ============================================================
#  ROUTES  (one function per URL)
# ============================================================

@app.route("/")
def home():
    """Home page — hero, menu highlights, reviews, about preview."""
    return render_template("home.html", menu_items=menu_items, reviews=reviews)


@app.route("/about")
def about():
    """About Us page — story, mission & vision, café interiors."""
    return render_template("about.html")


@app.route("/blog")
def blog():
    """Blog page — grid of coffee articles."""
    return render_template("blog.html", posts=blog_posts)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    """
    GET  → show the contact form
    POST → validate fields and flash a success/error message
    """
    if request.method == "POST":
        name    = request.form.get("name",    "").strip()
        email   = request.form.get("email",   "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("⚠️ Please fill in all fields before submitting.", "error")
            return redirect(url_for("contact"))

        flash(f"✅ Thank you, {name}! We'll reply to {email} within 24 hours.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/order")
def order():
    """Order page — coffee ordering form."""
    return render_template("order.html")


@app.route("/submit_order", methods=["POST"])
def submit_order():
    """Process the coffee order form and show confirmation."""
    name        = request.form.get("name",        "").strip()
    email       = request.form.get("email",       "").strip()
    coffee_type = request.form.get("coffee_type", "").strip()
    quantity    = request.form.get("quantity",    "1").strip()
    address     = request.form.get("address",     "").strip()

    if not all([name, email, coffee_type, quantity, address]):
        flash("⚠️ Please complete all order fields.", "error")
        return redirect(url_for("order"))

    data = {
        "type":        "order",
        "name":        name,
        "email":       email,
        "coffee_type": coffee_type,
        "quantity":    quantity,
        "address":     address,
        "total":       f"₹{int(quantity) * 200}",
    }
    return render_template("confirmation.html", data=data)


@app.route("/booking")
def booking():
    """Booking page — table reservation form."""
    return render_template("booking.html")


@app.route("/book_table", methods=["POST"])
def book_table():
    """Process the table booking form and show confirmation."""
    name   = request.form.get("name",   "").strip()
    phone  = request.form.get("phone",  "").strip()
    date   = request.form.get("date",   "").strip()
    time   = request.form.get("time",   "").strip()
    guests = request.form.get("guests", "").strip()

    if not all([name, phone, date, time, guests]):
        flash("⚠️ Please complete all booking fields.", "error")
        return redirect(url_for("booking"))

    data = {
        "type":   "booking",
        "name":   name,
        "phone":  phone,
        "date":   date,
        "time":   time,
        "guests": guests,
    }
    return render_template("confirmation.html", data=data)


# ============================================================
#  ENTRY POINT
# ============================================================
if __name__ == "__main__":
    print("\n☕  Radha Cafe server is brewing...")
    print("🌐  Visit → http://127.0.0.1:5000\n")
    app.run(debug=True)
