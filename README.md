# Niche Cafe & Custom Drink Tracker

A full-stack web application for logging custom espresso and coffee orders, filtering by local cafes, and tracking average spending and estimated caffeine intake.

## Tech Stack
- **Frontend:** HTML5, CSS3 (Responsive Flexbox/Grid), Jinja2
- **Backend:** Python 3, Flask
- **Database:** SQLite3

##  Key Features
- **Full CRUD Operations:** Create, read, update, and delete custom drink logs with persistent SQLite storage.
- **Dynamic Cafe Filtering:** Filter saved orders by coffee shop using parameterized SQL queries.
- **Live Analytics Dashboard:** Automatically calculates total orders, average drink price, and total estimated caffeine (mg).

## How to Run Locally
1. Clone the repository: `git clone https://github.com`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app.py`
4. Open `http://127.0.0.1:5000` in your browser.
