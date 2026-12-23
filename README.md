# Pahtama Seller – Time Coverage & Route V2 (Python)

This project converts the original mobile-friendly HTML demonstration into a
local Python Flask web application. It preserves the navy/dark design and
Home, Route, Shops and Alerts screens. Original V2 is retained in original/.

## Windows quick start
1. Install Python 3.10 or later from https://www.python.org/downloads/.
   Enable Add Python to PATH during installation.
2. Extract the ZIP and open the extracted project folder.
3. Double-click run_windows.bat. It creates a virtual environment, installs
   Flask and starts the server. Leave the window open.
4. Open http://127.0.0.1:8000/ in Chrome or Edge. Ctrl+C stops the server.

## Manual setup in VS Code (Windows PowerShell)
Open the project folder, then Terminal > New Terminal:

    py -3 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe app.py

On Linux/macOS, use python3 -m venv .venv, then
.venv/bin/python -m pip install -r requirements.txt and .venv/bin/python app.py.

## Project files
- app.py – Flask routes, JSON API and local server.
- services/planning.py – sample master data, time coverage, daily target, balance,
  Haversine distance and exhaustive shortest open route for four demonstration shops.
- templates/index.html – HTML layout.
- static/style.css – dark mobile theme.
- static/app.js – interactive UI, browser session state, GPS and online maps.
- tests/test_app.py – Python unit and Flask API tests.
- original/ – unchanged source HTML for reference.
- requirements.txt – Flask dependency.
- run_windows.bat – Windows setup and launch.
- .gitignore – excludes derived files and common confidential business data.

## Test
Run from the project folder after installation:

    .\.venv\Scripts\python.exe -m unittest discover -s tests -v

## API
GET /api/demo supplies sample route and shop data.
POST /api/plan accepts target, actual (million MMK), total, days,
start [latitude, longitude], pending (shop index list), optimize (boolean).
It returns metrics and route sequence/distance/saving.

## Git
Initialize the root folder (no remote is configured):
    git init
    git add .
    git commit -m "Initial Python Flask version of Pahtama Route V2"
Use a private company-approved repository. Review files for confidential
data before pushing; .gitignore alone cannot remove committed secrets.

## Demo scope
Four sample routes share four illustrative customer coordinates. Browser state
resets on reload; there is no database, login, ERP integration or background push.
Route optimization minimizes straight-line distance, not actual travel time.
Leaflet, OpenStreetMap and OSRM need internet; external road routing may fail,
in which case the straight-line estimate remains. GPS requires permission.
GPS locates the route start; shop check-in/out is simulated as in original V2.
Location and coordinates are sent to the external routing service when using maps.
No production use with confidential data without privacy, security and integration review.
The server binds to localhost for development, not a production deployment.
