$code = @'
# CST1510 Data App

**Student:** Jay Narolkar, Year 1, AI and Data Science
**Module:** CST1510, Coursework 2

A web app I built in Python with Streamlit. You can create an account, log in, and then look at, search, chart and change data stored in a database.

## What it does

- **Register and log in.** Passwords are hashed with bcrypt, so they are not saved as plain text.
- **Data page.** Shows the data in a table. You can search a column, filter by a number range and sort.
- **Dashboard page.** Pick a text column to group by and a number column to measure. It shows summary numbers and charts.
- **Manage page.** Add a new row, edit a value, or delete a row.
- **Log out** button on the home page.

Pages other than the home page need a login. If you are not logged in, they show a message and stop.

## Technologies used

- Python 3
- Streamlit (the web pages)
- pandas (working with tables of data)
- SQLite (the database)
- bcrypt (hashing passwords)

## Project files

```
CST1510_CW2/
  main.py              home page with Log in and Register
  pages/
    1_Data.py          see, search and sort the data
    2_Dashboard.py     numbers and charts
    3_Manage.py        add, edit and delete rows
  app_model/
    db.py              connects to the database
    schema.py          creates the users table
    users.py           register and log in code
    records.py         reads and changes the data
    session.py         remembers who is logged in
  fetch_data.py        gets the raw data
  load_data.py         puts the data into the database
  requirements.txt     libraries to install
```

The pages do not contain any SQL. They call functions from the `app_model` folder, which keeps the code organised.

## How to run it

1. Download or clone the project:
   ```
   git clone https://github.com/jaynarolkar/CST1510_CW2.git
   cd CST1510_CW2
   ```
2. Install the libraries:
   ```
   python -m pip install -r requirements.txt
   ```
3. Load the data into the database:
   ```
   python load_data.py
   ```
4. Start the app (from inside the `CST1510_CW2` folder):
   ```
   streamlit run main.py
   ```
5. A browser tab opens. Register an account, log in, then use the menu on the left.

## Problems I ran into

| Problem | What fixed it |
|---|---|
| `No module named 'app_model'` | Run `streamlit run main.py` from inside the `CST1510_CW2` folder |
| "Please log in first" | Log in on the home page first |
| "The database has no data yet" | Run `python load_data.py` |
| No pages in the menu | The folder must be called exactly `pages`, next to `main.py` |

## What I learned

- How a Streamlit page re-runs from top to bottom every time you click something, and how `st.session_state` remembers things between runs.
- Why passwords are hashed instead of stored directly.
- How to split code into a package so the pages stay simple.
- How to read data from a SQLite database into pandas and show it as a table and charts.

## Notes

The database file `DATA/app.db` is not uploaded to GitHub, because it can contain user data. Run `load_data.py` to create it on your own computer.
'@
[System.IO.File]::WriteAllText((Join-Path (Get-Location) "README.md"), $code)
Get-Content README.md -TotalCount 3
