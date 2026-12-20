<div align="center">

# GitHub Repository Explorer

**A Python-based web application that allows users to explore, analyse and manage GitHub repository data, with secure user authentication, interactive dashboards and an AI-powered data assistant.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Live App](https://your-app.streamlit.app) · [Demo Video]#failed to paste link for the video(Total 0 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com/leanemadiye/CST1510_CW2.git
 + 9fa77c9...cb466b0 main -> main (forced update) · [Report a Bug](https://github.com/leanemadiye/CST1510_CW2.git)

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

![alt text](image-1.png)
---

## About

GitHub Repository Explorer is a web application that is developed using Python and Streamlit. It allows users to explore and analyse repository information from the Python Software Foundation's GitHub organisation.The application gives interactive data visualisations, repository management, secure user accounts and an AI assistant that answers questions using information from the available dataset.

 ## Features

- User Registration and Login: Allows users to create accounts and securely log in to the application.
- Data Exploration: Displays GitHub repository data, including repository names, programming languages, stars, forks and open issues.
- Interactive Dashboard: Presents repository information through summary metrics, charts and visualisations.
- Repository Management: Allows users to add, edit and delete repository records.
- AI Data Assistant: Allows users to ask questions about the dataset and receive answers based on the available repository information.
- Automated Testing: Includes tests to check that important application functions work correctly.

## Tech Stack

- Python: Main programming language.
- Streamlit: Used to build the web application and its interactive pages.
- SQLite: Used to store user accounts and repository records.
- Pandas: Used to organise and work with repository data.
- Matplotlib: Used to create charts and visualisations.
- Requests: Used to retrieve data from the web.
- Bcrypt: Used to hash user passwords securely.
- Groq: Provided the AI service used by the data assistant.
- Pytest: Used for automated testing.

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/leanemadiye/CST1510_CW2
cd CST1510_CW2

Before running the project, make sure you have:

- Python installed.
- Git installed.
- Visual Studio Code or another code editor.
- An internet connection to install the required packages.

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Project Structure

```text

CST1510_CW2/
│
├── app_model/
│   ├── schema.py  # Table definitions
│   ├── users.py   # User registration and login
│   ├── ai.py
│   ├── db.py  # Database connection
│   ├── records.py
│   └── session.py
│
├── DATA/  # Raw data and SQLite file
│   ├── raw.csv
│   └── app.db
│
├── pages/
│   ├── 1_Data.py   # Data dashboard and CRUD
│   ├── 2_Dashboard.py
│   ├── 3_Manage.py
│   └── 4_Ask_AI.py  # AI chat assistant
│
├── Tests/
│   └── test_project.py
│
├── practice/
│
├── main.py       # Streamlit entry point (login / home)
├── fetch_data.py # Downloads data from the source
├── load_data.py
├── requirements.txt
└── README.md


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

Leane N Madiye · Student ID:M01135469· [GitHub](https://github.com/leanemadiye/CST1510_CW2.git)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** *Github repositories *"https://api.github.com/orgs/python/repos"
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** *ChatGPT was used as a support tool during the development of this project. It helped explain programming concepts, including Python, Streamlit, SQLite, database operations and password security. It also provided help when investigating errors and understanding how different parts of the application worked.Generative AI was used to support learning, problem-solving and trouble shooting. *
