# 🐍 100 Days of Python

My journey through **100 Days of Code: The Complete Python Pro Bootcamp**: one project a day, from simple console scripts to GUIs, APIs, web scraping and data science.

![Days completed](https://img.shields.io/badge/days%20completed-21%2F100-blue)
![Python](https://img.shields.io/badge/python-3.x-yellow)

## 📊 Progress

```
[████░░░░░░░░░░░░░░░░] 21 / 100 days
```

| Stage | Days | Completed |
|---|---|---|
| 🟢 Beginner | 1–14 | 11 |
| 🟡 Intermediate | 15–31 | 5 |
| 🟠 Intermediate+ | 32–58 | 4 (incl. 2 web) |
| 🔵 Advanced / Data Science | 59–100 | 1 |

> Days that aren't listed here were done as course exercises without a saved project, or haven't been done yet.

## ✅ Solved Challenges Tracker

| Day | Project | Level | Key concepts | Status |
|---|---|---|---|---|
| 1 | [Band Name Generator](day1/) | Beginner | Variables, Printing to the console, Getting user input | ✅ |
| 2 | [Tip Calculator](day2/) | Beginner | Math operators, Type conversion (float), Debugging | ✅ |
| 3 | [Treasure Island](day3/) | Beginner | Conditionals (if / elif / else), Nested conditions, Functions | ✅ |
| 4 | [Rock Paper Scissors](day4/) | Beginner | random module, Lists and indexing, Input validation | ✅ |
| 5 | [PyPassword Generator](day5/) | Beginner | for loops, range(), Random selection and shuffling | ✅ |
| 6 | [Hangman](day6/) | Beginner | while loops, Importing your own modules, Lists and string handling | ✅ |
| 8 | [Caesar Cipher](day8/) | Beginner | Functions with parameters, ord() / chr(), Loops with conditions | ✅ |
| 9 | [Private Bidding Auction](day9/) | Beginner | Dictionaries and lists of dicts, Input validation with try / except, Refactored into an Auction class (main_oop.py) | ✅ |
| 10 | [Calculator](day10/) | Beginner | Functions with outputs, Print vs. return, Storing functions in a dictionary | ✅ |
| 13 | [Debugging Exercises](day13/) | Beginner | Reading error messages, Reasoning through logic step by step, Order of conditions (see FizzBuzz) | ✅ |
| 14 | [Higher Lower Game](day14/) | Beginner | Working with lists of dictionaries, Breaking a program into functions, Game loops and scoring | ✅ |
| 15 | [Coffee Machine (Procedural)](day15/) | Intermediate | Nested dictionaries, Global state, Breaking a problem into steps | ✅ |
| 16 | [Coffee Machine (OOP)](day16/) | Intermediate | Classes and objects, Attributes and methods, Splitting code across modules | ✅ |
| 25 | [U.S. States Game](day25/) | Intermediate | Reading CSV data with pandas, DataFrames and Series, Turtle graphics | ✅ |
| 28 | [Pomodoro Timer](day28/) | Intermediate | Tkinter GUI (Canvas, Label, Button), window.after() for countdowns, Managing state with globals | ✅ |
| 29 | [Password Manager](day29/) | Intermediate | Tkinter forms and message boxes, Reading and writing JSON, Exception handling | ✅ |
| 35 | [Rain Alert](day35/) | Intermediate+ | Calling REST APIs with requests, API keys and environment variables, Parsing JSON responses | ✅ |
| 41 | [Personal Website (HTML)](day41/) | Web | HTML structure and tags, Images and links, Multi-page navigation | ✅ |
| 42 | [Multi-Page Website + Forms](day42/) | Web | HTML forms and inputs, Tables and lists, Linking pages together | ✅ |
| 45 | [Top 100 Movies Scraper](day45/) | Intermediate+ | Web scraping with BeautifulSoup, Inspecting HTML with DevTools, Writing to text files | ✅ |
| 80 | [Boston House Price Prediction](day80/) | Data Science | Descriptive statistics and EDA, Train/test split, Multivariable linear regression | ✅ |

Every day folder has its own `README.md` (what it does, what I learned, how to run it) and a `screenshots/` folder for demos.

## 📁 Repository Structure

```
100DaysofPython/
├── README.md          ← you are here (tracker)
├── day1/
│   ├── README.md      ← project write-up + demo section
│   ├── screenshots/   ← put demo images / GIFs here
│   └── day1.py
├── day2/
└── ...
```

## ▶️ Running a project

```bash
git clone https://github.com/Juaaanits/100DaysofPython.git
cd 100DaysofPython/day14
python main.py
```

Most projects only use the standard library. Some need extra packages (each day's README lists them):

```bash
pip install pandas pyperclip pillow requests beautifulsoup4 numpy matplotlib seaborn jupyter
```

## ➕ Adding a new day

1. Create a `dayN/` folder at the root with a `screenshots/` subfolder.
2. Copy any day's `README.md` as a template and fill it in.
3. Add a row to the tracker table above and bump the progress bar and badge.

## 📸 Adding screenshots

1. Save an image (`.png`, `.jpg` or `.gif`) into `dayN/screenshots/`, for example `demo.png`.
2. In that day's `README.md`, change `<!-- ![Day N demo](screenshots/demo.png) -->` to `![Day N demo](screenshots/demo.png)`.

Terminal apps: a screenshot of a full run works well. GUI apps (Days 25, 28, 29): a short GIF shows them best.
