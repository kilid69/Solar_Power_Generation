import os
import logging
import dash
import dash_bootstrap_components as dbc
from src.layout import feedback_form, sidebar
from src import callbacks
from dash import dcc, html
import dash_auth
from dotenv import load_dotenv
from flask import request

# Load variables
load_dotenv()

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - VISITOR: %(message)s')
logger = logging.getLogger()

app = dash.Dash(external_stylesheets=[dbc.themes.BOOTSTRAP], suppress_callback_exceptions=True)

# Expose the underlying Flask server for logging and deployment
server = app.server

# Setup Authentication
USERNAME = os.getenv("DASH_USER")
PASSWORD = os.getenv("DASH_PASS")

auth = dash_auth.BasicAuth(
    app,
    {USERNAME: PASSWORD}
)

# Add the Logger Hook
@server.before_request
def log_visitor_access():
    if request.path == "/":
        visitor_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
        logger.info(f"New access detected from IP: {visitor_ip}")

# main contents
content = html.Div(id="page-content")

app.layout = html.Div([dcc.Location(id="url"), sidebar, feedback_form, content])

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=8050)