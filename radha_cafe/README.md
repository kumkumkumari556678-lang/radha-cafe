# ☕ Radha Cafe — Flask Website

A fully functional, visually appealing multi-page café website built with Python Flask.

---

## 📁 Project Structure

```
radha_cafe/
├── app.py                      ← Main Flask app (all routes + logic)
├── requirements.txt            ← Python dependencies
│
├── templates/                  ← Jinja2 HTML templates
│   ├── base.html               ← Master layout: sticky navbar + footer
│   ├── home.html               ← Homepage (hero, products, reviews, CTA)
│   ├── about.html              ← About page (story, mission, interiors)
│   ├── blog.html               ← Blog grid with 4 posts
│   ├── contact.html            ← Contact form with info sidebar
│   ├── order.html              ← Coffee order form with menu sidebar
│   ├── booking.html            ← Table booking form
│   └── confirmation.html       ← Post-submission confirmation
│
└── static/
    └── css/
        └── style.css           ← Complete stylesheet (700+ lines)
```

---

## 🚀 How to Run

### Step 1 — Install Python 3.8+
Check: `python --version`

### Step 2 — Install Flask
```bash
pip install flask
```
Or use the requirements file:
```bash
pip install -r requirements.txt
```

### Step 3 — Navigate into the folder
```bash
cd radha_cafe
```

### Step 4 — Start the server
```bash
python app.py
```

### Step 5 — Open your browser
Visit: **http://127.0.0.1:5000**

---

## 🌐 Pages & Routes

| URL            | Page              | Description                                |
|----------------|-------------------|--------------------------------------------|
| `/`            | Home              | Hero, popular picks, about preview, reviews |
| `/about`       | About Us          | Founder story, mission & vision, interiors  |
| `/blog`        | Blog              | 4 coffee/culture blog cards                 |
| `/contact`     | Contact           | Contact form + address/hours sidebar        |
| `/order`       | Order Coffee      | Online coffee ordering form                 |
| `/booking`     | Book a Table      | Table reservation form                      |
| `/submit_order`| (POST handler)    | Processes order → confirmation page         |
| `/book_table`  | (POST handler)    | Processes booking → confirmation page       |

---

## ✨ Features

- **Sticky navbar** with mobile hamburger menu
- **Hero section** with animated floating coffee cup + steam lines
- **Scrolling ticker strip** with menu items
- **4 product cards** (Masala Latte, Filter Kaapi, Saffron Cappuccino, Cold Brew)
- **About preview** with overlapping photo layout
- **4 customer review cards** on dark background
- **Blog grid** with category badges and author avatars
- **Contact form** with flash success/error messages
- **Coffee order form** with 8 options dropdown + price sidebar
- **Table booking form** with date picker (past dates disabled)
- **Confirmation page** showing all submitted data
- **Full responsive design** — mobile, tablet, desktop
- **Google Fonts**: Playfair Display + DM Sans

---

## 🎨 Design

- **Aesthetic**: Warm Indian-Heritage Café
- **Colors**: Deep chai brown · Saffron gold · Terracotta · Ivory cream
- **Fonts**: Playfair Display (serif headings) + DM Sans (clean body text)
- **Animations**: Floating cup, steam lines, scroll-reveal cards, marquee ticker

---

## 📝 Beginner Notes

1. **No database needed** — all data stored in Python lists in `app.py`
2. **`url_for()`** — always used for links and static files, never hardcoded
3. **Flash messages** — built-in Flask way to show one-time alerts
4. **`{% block content %}`** — Jinja2 blocks let child templates inject content into `base.html`
5. **`debug=True`** — auto-reloads on save; remove this in production

---

Made with ☕ and Python Flask
