from dash import html
import dash_bootstrap_components as dbc
from solar_plant import callbacks
from solar_plant.power_prediction.layout import power_prediction_content
from solar_plant.maintenance_prediction.layout import maintenance_prediction_content

dashboard = 'solar-plant'
tab_1 = 'power-prediction'
tab_2 = 'maintenance-prediction'

# Tabs
tabs = html.Div(
    id=f'{dashboard}-tabs',
    className='tabs-container',
    children=[
            html.Div('Power Prediction', className='tab-item', id=f'{dashboard}-{tab_1}'),
            html.Div('Maintanance Prediction', className='tab-item', id=f'{dashboard}-{tab_2}'),
        ]
)

# content
solar_plant_content = html.Div([
                            dbc.Row(dbc.Col([
                                tabs
                                ], xs=10, sm=10, md=8, lg=6, xl=4),justify='center'),
                            dbc.Row([
                                dbc.Col([
                                    html.Div(power_prediction_content(f'{dashboard}-{tab_1}'), id=f'{dashboard}-content-{tab_1}'),
                                    html.Div(maintenance_prediction_content, id=f'{dashboard}-content-{tab_2}', style={'display': 'none'}),
                                ])
                            ])
                            
                        ], 
                        # id = "solar-plant-content",
                        className="page-content")

