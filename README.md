# 📚 Book Trends Dashboard

An interactive data pipeline project that scrapes book information from an online bookstore, cleans the data, stores it in a database, and visualizes insights using a Streamlit dashboard.

---

# 🚀 Features

- Multi-page web scraping
- Data cleaning and preprocessing
- SQLite database integration
- Interactive Streamlit dashboard
- Search and filtering system
- Dynamic charts and metrics
- CSV export functionality
- Automated pipeline support

---

# 🛠 Tech Stack

- Python
- BeautifulSoup
- Pandas
- SQLite
- Streamlit

---

# 📂 Project Structure

```bash
movie-dashboard/
│
├── app.py
├── scraper.py
├── cleaner.py
├── database.py
├── books.csv
├── cleaned_books.csv
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/ananya404/book-trends-dashboard.git
```

---

## 2. Navigate to Project

```bash
cd book-trends-dashboard
```

---

## 3. Create Virtual Environment

### Linux / Kali

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

## Run Scraper

```bash
python scraper.py
```

---

## Clean Data

```bash
python cleaner.py
```

---

## Create Database

```bash
python database.py
```

---

## Launch Dashboard

```bash
streamlit run app.py
```

Open browser:

```text
http://localhost:8501
```

---

# 📊 Dashboard Features

- Interactive search
- Price filtering
- Availability analysis
- Top expensive books
- Download filtered CSV
- Dynamic visualizations

---

# 🔄 Automation

The project can be automated using Python scheduling libraries like:

- schedule
- cron jobs

---

# 📈 Future Improvements

- AI-based trend prediction
- Real-time scraping updates
- Cloud database integration
- User authentication
- Advanced analytics dashboard

---

# 📌 Data Source

Books data scraped from:

https://books.toscrape.com/

---

# 👨‍💻 Author

Ananya A

---
