# Flask guestbook

Submit a message and refresh the page. It should appear exactly once. Restart the server and the guestbook starts empty again.

[Follow the lesson on olilegg.com](https://olilegg.com/learning/flask-guestbook) or run this finished version locally. Use Python 3.11 or newer. Download and extract the ZIP or clone this repository, then open a terminal in the folder containing requirements.txt.

## Create a virtual environment

Windows (Command Prompt):

    py -m venv .venv
    .venv\Scripts\activate.bat

macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate

## Install and run

    python -m pip install -r requirements.txt
    python -m flask --app app run --without-threads

Open http://127.0.0.1:5000/ and sign the guestbook. Stop with Ctrl+C.

Keep the single-thread option: both routes share one in-memory SQLite connection created on the main thread. This is a local learning project, not a production server. No database setup is needed.

## Run the tests

    python -m pytest -q

Expect two passing tests. Each test creates its own app with an empty database.

## Explore the files

- [app.py](app.py) creates the database, displays messages and handles form submissions.
- [templates/index.html](templates/index.html) contains the form and the Jinja loop that lists messages.
- [test_app.py](test_app.py) checks a successful signature and a blank submission.
