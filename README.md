# Flask and MongoDB — User Registration

A small Flask app with a registration form. Submitted name and email are stored in a MongoDB Atlas collection. A separate JSON endpoint returns sample users from a local file.

**GitHub repository:** https://github.com/ayushray198-coder/Flask_project_Ayush

## What this project does

1. `GET /` shows a registration form (name and email).
2. `POST /submit` checks that both fields are filled, then inserts one document into the `users` collection.
3. On success the browser is redirected to `GET /success`.
4. If MongoDB cannot be reached, the form is shown again with an error message.
5. `GET /api` reads `data/users.json` and returns that list as JSON. This route does not use MongoDB.

## Packages

Listed in `requirements.txt`:

| Package | Role |
| --- | --- |
| Flask | Web server, routes, and HTML templates |
| pymongo | MongoDB driver used to insert the form data |
| python-dotenv | Loads `MONGO_URI` and `DB_NAME` from `.env` |

Flask also installs Blinker, Click, ItsDangerous, Jinja2, MarkupSafe, and Werkzeug. PyMongo installs dnspython, which resolves the `mongodb+srv://` host.

## Project layout

```text
app.py                  starts Flask and registers the blueprints
requirements.txt        Python packages to install
.env                    MongoDB connection values (not committed)
config/database.py      creates the MongoClient and returns the users collection
routes/form_routes.py   /, /submit, and /success
routes/api_routes.py    /api
templates/index.html    registration form
templates/success.html  success page
static/style.css        page styles
data/users.json         sample data for /api
screenshots/            form, error, and success screenshots
```

## Setup commands

Commands used on Windows PowerShell. Run them from the project folder.

Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

`pip install` was blocked on this machine by an Application Control policy (`pip.exe` could not start). Installing through Python works:

```powershell
python -m pip install -r requirements.txt
```

Create a `.env` file in the project folder. Use your own Atlas username, password, and cluster host. Do not commit this file.

```text
MONGO_URI=mongodb+srv://<username>:<password>@<cluster-host>/
DB_NAME=flask_db
```

In Atlas, open **Network Access** and add your current public IP. If the IP is missing, Atlas closes the TLS connection and the form shows “Unable to save your registration.”

Start the app:

```powershell
python app.py
```

The development server listens at [http://127.0.0.1:5000](http://127.0.0.1:5000).

Server output after a successful start:

```text
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

## How a submission is saved

`config/database.py` reads `.env`, connects with `MongoClient`, and returns the `users` collection in the `flask_db` database.

`routes/form_routes.py` reads `name` and `email` from the POST body. Empty values return the form with status 400. A valid pair is inserted as:

```json
{ "name": "Ayush kumar rai", "email": "ayushray123@gmail.com" }
```

A successful insert responds with `302` and the browser loads `/success` (`200`). A `PyMongoError` returns the form again with status 500.

## Screenshots

Registration form at `http://127.0.0.1:5000`, filled in before submit:

![Registration form with name and email](<screenshots/Screenshot 2026-12-07 115925.png>)

After submit, the app redirects to `/success`:

![Success page after the form is saved](<screenshots/Screenshot 2026-12-07 115936.png>)

Terminal lines for that request:

```text
127.0.0.1 - - [07/Dec/2026 11:58:55] "POST /submit HTTP/1.1" 302 -
127.0.0.1 - - [07/Dec/2026 11:58:55] "GET /success HTTP/1.1" 200 -
```

`302` is the redirect. `200` is the success page.

## Troubleshooting

Before the Atlas Network Access list included this computer’s IP, `POST /submit` failed and the form showed this error:

![Form error when MongoDB rejects the connection](<screenshots/Screenshot 2026-12-07 114653.png>)

The matching terminal line was:

```text
127.0.0.1 - - [07/Dec/2026 11:46:26] "POST /submit HTTP/1.1" 500 -
```

PyMongo reported `ServerSelectionTimeoutError` with `TLSV1_ALERT_INTERNAL_ERROR`. Atlas returns that TLS alert when the client IP is not allowed. Adding the current IP under **Network Access**, waiting until it is Active, and starting `python app.py` again fixed the save.

## Submission notes

- Keep the source, this README, and the `screenshots` folder together.
- Do not put `venv/` or the real `.env` password into git. Both are listed in `.gitignore`.
- Zip the project folder as `Flask_and_MongoDB_YourName.zip` and upload that single zip.
- GitHub: https://github.com/ayushray198-coder/Flask_project_Ayush
