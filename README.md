# Python GitHub Repositories Explorer

A Streamlit web application for exploring, visualising, managing, and chatting with data about the official Python organisation's GitHub repositories stored in SQLite. Built for developers and learners who want an interactive dashboard and AI-assisted data analysis with secure login.

**Data:** GitHub REST API — Python organisation repositories (`https://api.github.com/orgs/python/repos`)

## Run it

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app