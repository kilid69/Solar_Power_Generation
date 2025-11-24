import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, dcc, html, callback, State
from solar_plant.power_prediction import callbacks

def input_params(dashboard): 
        return html.Div(
        [
            dbc.Row([
                dbc.Col(
                    [   
                        html.Div(className="space-input-params"),
                        dropdown(dashboard),
                        html.Hr(),
                        html.P("In the actual data, one new sample is generated every 15 minutes. But here you can change the speed of the simulation:"),
                    ],
                    # className="mb-3",
                    xs=12
                ),
            ], justify="center")

        ],
        className="card-input-params",
    )

def power_prediction_content(dashboard):
            return html.Div([
                    dbc.Row([
                    dbc.Col([
                        input_params(dashboard)
                        ], xs=12, sm=12, md=3, lg=4, xl=3),
                    dbc.Col([
                        graph(dashboard)
                    ],xs=12, sm=12, md=5, lg=6, xl=9),
                    ])
                    
                ], 
                # id = "sub-prod-1-content",
                # className="tabs-content"
                )
                        
def dropdown(dashboard):
        return html.Div([
            html.H5("Simulation Speed in (s):"),
            
                # The dropdown component
                dcc.Dropdown(
                    id=f'{dashboard}-sim-dropdown',
                    options=[
                        {'label': '5 (s)', 'value': 5},
                        {'label': '10 (s)', 'value': 10},
                        {'label': '30 (s)', 'value': 30},
                        {'label': '60 (s)', 'value': 60}
                    ],
                    value=10,
                    clearable=False,
                    style={'width': "100%"}
                ),
                
                html.Div(id='output-container', style={'margin-top': '20px'})
            ])

def graph(dashboard):
        return html.Div(
        [
            dbc.Row([
                dbc.Col(
                    [   
                        html.Div(dcc.Graph(id=f'{dashboard}-scatter'), className='graph'),
                        dcc.Interval(id=f'{dashboard}-sim-interval', interval=10000, n_intervals=0),
                        html.P([
                            "INFO:", html.Br(),
                            "Blue line is the previous trained data.", html.Br(),
                            "Every couple of seconds one sample will be added to the plot with two colors:", html.Br(),
                            "  - Red is the machine learning prediction.", html.Br(),
                            "  - Green is the actual power, recorded by sensors.", html.Br(),
                            "You can zoom into the plot to see better. Double click on the plot too zoom out.", html.Br(),
                            "By default every 10 seconds one sample will be predicted. You can change the simulation speed using the dropdown on the left."
                        ], style={"margin-left": "40px"})
                    ],
                    xs=12
                ),
            ], justify="center")

        ],
        className="card-graph",
    )