import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, dcc, html, callback, State

input_params = html.Div(
        [
            dbc.Row([
                dbc.Col(
                    [   
                        html.Div(className="space-input-params"),
                        html.Div(
                            html.H3("Under Construction!"),
                        ),

                    ],
                    # className="mb-3",
                    xs=12
                ),
            ], justify="center")

        ],
        className="card-input-params",
    )

maintenance_prediction_content = html.Div([
                            dbc.Row([
                            dbc.Col([
                                input_params
                                ], xs=12, md=4, xl=3),
                            ])
                            
                        ], 
                        # id = "sub-prod-2-content",
                        # className="tabs-content"
                        )
                        