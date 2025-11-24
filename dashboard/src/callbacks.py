import dash
import dash_bootstrap_components as dbc
from dash import Input, Output, dcc, html, callback, State
from solar_plant.layout import solar_plant_content

# Callback to toggle the feedback form visibility
@callback(
    Output("feedback-form", "style"),
    Input("feedback-button", "n_clicks"),
    Input("btn-submit-feedback", "n_clicks"),
    Input("btn-feedback-close", "n_clicks"),
    Input("img-feedback", "n_clicks"),
    State("feedback-form", "style"),
)
def toggle_feedback(n_clicks_feedback, n_clicks_send, n_clicks_close, n_clicks_img, current_style):
    if n_clicks_feedback or n_clicks_send or n_clicks_close or n_clicks_img:
        if current_style["display"] == "none":
            return {**current_style, "display": "block"}
        else:
            return {**current_style, "display": "none"}
    return current_style

# render the page content
@callback(Output("page-content", "children"), 
          [Input("url", "pathname")])
def render_page_content(pathname):
    if pathname == "/":
        return solar_plant_content
    # elif pathname == "/page-1":
    #     return prod_2_content
    # elif pathname == "/page-2":
    #     return html.P("Oh cool, this is page 2!")
    # If the user tries to reach a different page, return a 404 message
    return html.Div(
        [
            html.H1("404: Not found", className="text-danger"),
            html.Hr(),
            html.P(f"The pathname {pathname} was not recognised..."),
        ],
        className="p-3 bg-light rounded-3",
    )
    
# Callback to handle sidebar toggle
@callback(
    Output("sidebar", "className"),
    Input("toggle-button", "n_clicks"),
    State("sidebar", "className"),
)
def toggle_sidebar(n_clicks, current_class):
    if n_clicks:
        return "sidebar expanded" if "expanded" not in current_class else "sidebar"
    return current_class