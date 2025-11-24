from dash.dependencies import Input, Output, State
import dash
from dash import callback

dashboard = 'solar-plant'
tab_1 = 'power-prediction'
tab_2 = 'maintenance-prediction'

active_tab_style = {
    'color': '#00b0e9',
    'border-bottom': '5px solid #00b0e9',
}

# Callback to handle tab switching
@callback(
    Output(f'{dashboard}-content-{tab_1}', 'style'),
    Output(f'{dashboard}-content-{tab_2}', 'style'),
    Output(f'{dashboard}-{tab_1}', 'style'),
    Output(f'{dashboard}-{tab_2}', 'style'),
    Input(f'{dashboard}-{tab_1}', 'n_clicks'),
    Input(f'{dashboard}-{tab_2}', 'n_clicks'),
)
def switch_tabs(tab1, tab2):
    ctx = dash.callback_context
    if tab1 is None and tab2 is None:
        return {'display': 'block'}, {'display': 'none'}, active_tab_style, {}
    
    clicked_id = ctx.triggered[0]['prop_id'].split('.')[0]
    print(clicked_id)
    if clicked_id == f'{dashboard}-{tab_1}':
        return {'display': 'block'}, {'display': 'none'}, active_tab_style, {}
    elif clicked_id == f'{dashboard}-{tab_2}':
        return {'display': 'none'}, {'display': 'block'}, {}, active_tab_style
    return {'display': 'block'}, {'display': 'none'}, active_tab_style, {}