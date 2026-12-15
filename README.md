
# CST1510_CW2 - Covid Checker App

# This app stores data from Covid-19 cases and allows users to check and sort the data, as well as modify cases that have been input.

[Demo Video](https://link-to-video) 

![!\[alt text\](Dashboard_Screenshot.png)](Dashboard_Screenshot.png)

</div>

---

## About

This app allows users to visualise Covid-19 data as well as search, compare and manage the data. The data stored includes countries, continents, overall cases, active cases, deaths and recoveries.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using groq
- **External data** – fetched from the web ("https://disease.sh/v3/covid-19/countries") and loaded automatically from a csv file

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.15 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq (OpenAI) |

## Getting Started

**Prerequisites:** Python 3.12+ and Git.

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY="your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Open the **Dashboard** page to view summarised data about the cases.
3. Add, edit or delete records on the **Manage** page.
4. Open the **Ask AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # Data table that can be sorted and filtered
│   ├── 2_Dashboard.py   # Data dashboard
|   ├── 3_Manage.py      # CRUD
|   └── 4_Ask_AI.py      # AI chat assistant
├── app_model/
|   ├── ai.py            # Information on the AI provider and model
|   ├── session.py       # Session states for the app (e.g. logged in or not)
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions used when creating the users table
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt     # The requirements needed in order for the app to work
├── .gitignore           # Folders and files that I don't want to push to my git
└── README.md            # Summary of this program
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.


## Author

**Abisola Afolabi** · M01144014 · [GitHub](https://github.com/Abisola8/CST1510_CW2)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** Covid-19 "https://disease.sh/v3/covid-19/countries"
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Used Claude to help explain the Git, Groq and deployment errors I got when running this project on streamlit so that I could go back and fix issues in my code or add missing values.