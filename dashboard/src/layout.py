import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, dcc, html, callback, State

# feedback form structure
form = html.Div([
    dbc.Row([
        dbc.Col(html.H2("Feedback Form"), xs=10),
        dbc.Col(html.Div(className="btn-container-feedback-close",
                         children=html.Button("Close", id="btn-feedback-close", className="btn-feedback-close")), 
                xs=2)],
            style={'justify':'center', 'margin':'5px', 'padding':'5px'}),
    dbc.Row([
        dbc.Col(dbc.Input(id='input_name',placeholder="Enter your name ...", size="md", className="mb-3"), 
                xs=12),
        dbc.Col(dbc.Input(id='input_email',placeholder="Enter your Email address ...", size="md", className="mb-3"),
                xs=12)
    ], style={'justify':'center', 'margin':'5px', 'padding':'5px'}),
    dbc.Row([
        dbc.Col(dbc.Textarea(id='input-comment', # className="mb-3", # submit_on_enter=False, 
                            placeholder="Write your feedback here...",
                            style={'height': '200px'}), 
                xs=12, lg=12, xl=12)
        ], style={'justify':'center', 'margin':'5px', 'padding':'5px'}),
    dbc.Row([
        dbc.Col(dbc.Button(
                "Sumbit feedback", id="btn-submit-feedback", className="kostal-button",
                n_clicks=0,
                style={'width': '100%', "verticalAlign": "middle"}
            ),xs=6)
    ], style={'justify':'center', 'margin':'5px', 'padding':'5px'}),
    html.Div(id='feedback-info', style={'margin-top': '10px'})
    ],
    style={'display': 'block'})

# Feedback form (initially hidden)
feedback_form = html.Div(
    id="feedback-form",
    style={"display": "none", "position": "absolute", "top": "50%", "left": "50%", "transform": "translate(-50%, -50%)", 
           "width": "600px", "height": "500px", "background-color": "#8cafd2", "z-index": "2000", "box-shadow": "0 4px 8px rgba(0,0,0,0.25)"},
    children=[
        form
    ],
)

# main sidebar
sidebar = html.Div(
    [
        html.Div([
            html.Button("☰", id="toggle-button", className="toggle-button"),
            html.Div(style={"flex": "1"}),
            html.Img(src="/assets/img/feedback.png",
                    style={"height": "30px", "width":"30px", "margin-left":"15px", "margin-bottom": "25px"},
                    id="img-feedback"),
        ],
            id="sidebar-close"),
        html.Div(
            children=[
                html.H2("Dashboard", id="sidebar-title"),
                html.Hr(),
                # html.P("Choose the Study", className="lead"),
                dbc.Nav(
                        [
                            dbc.NavLink("Solar Plant", href="/", active="exact"),
                            # dbc.NavLink("Page 1", href="/page-1", active="exact"),
                            # dbc.NavLink("Page 2", href="/page-2", active="exact"),
                        ],
                id="nav-links",
                vertical=True,
                pills=True,
                ),
                # Spacer div to fill space
                html.Div(style={"flex": "1"}),
                # Feedback button
                dbc.Nav(
                    dbc.NavLink("Feedback", id="feedback-button", active="exact"),
                    vertical=True,
                ),
            ],
            id="sidebar-content",
        )
    ],
    id = "sidebar",
    className="sidebar"
)

