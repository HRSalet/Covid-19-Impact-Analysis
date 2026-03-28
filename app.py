import pandas as pd
import plotly.graph_objs as go
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px

external_stylesheet = [
    {
        'href': "https://cdn.jsdelivr.net/npm/bootstrap@5.0.2/dist/css/bootstrap.min.css",
        'rel': "stylesheet",
        'integrity': "sha384-EVSTQN3/azprG1Anm3QDgpJLIm9Nao0Yz1ztcQTwFspd3yD65VohhpuuCOmLASjC",
        'crossorigin': "anonymous"
    }
]

# Load dataset
patients = pd.read_csv('state_wise_daily_data.csv')

total = patients.shape[0]
active = patients[patients['Status'] == "Confirmed"].shape[0]
recovered = patients[patients['Status'] == "Recovered"].shape[0]
deaths = patients[patients['Status'] == "Deceased"].shape[0]

options = [
    {'label': 'All', 'value': 'All'},
    {'label': 'Hospitalized', 'value': 'Hospitalized'},
    {'label': 'Recovered', 'value': 'Recovered'},
    {'label': 'Deceased', 'value': 'Deceased'},
]

options1 = [
    {'label': 'All', 'value': 'All'},
    {'label': 'Mask', 'value': 'Mask'},
    {'label': 'Oxygen', 'value': 'Oxygen'},
    {'label': 'Sanitizer', 'value': 'Sanitizer'},
]

options2 = [
    {'label': 'All', 'value': 'Status'},
    {'label': 'Red Zone', 'value': 'Red Zone'},
    {'label': 'Blue Zone', 'value': 'Blue Zone'},
    {'label': 'Green Zone', 'value': 'Green Zone'},
    {'label': 'Orange Zone', 'value': 'Orange Zone'},
]

app = dash.Dash(__name__, external_stylesheets=external_stylesheet)

app.layout = html.Div([
    html.H1("Corona Virus Pandemic", style={'textAlign': 'center', 'color': '#fff'}),

    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.H3("Total Cases", className="text-light"),
                    html.H4(total, className="text-light")
                ], className="card-body")
            ], className="card bg-danger")
        ], className="col-md-3"),

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Active Cases", className="text-light"),
                    html.H4(active, className="text-light")
                ], className="card-body")
            ], className="card bg-info")
        ], className="col-md-3"),

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Recovered Cases", className="text-light"),
                    html.H4(recovered, className="text-light")
                ], className="card-body")
            ], className="card bg-warning")
        ], className="col-md-3"),

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Total Deaths", className="text-light"),
                    html.H4(deaths, className="text-light")
                ], className="card-body")
            ], style={'backgroundColor': 'green'})
        ], className="col-md-3"),
    ], className="row"),

    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(id="plot-graph", options=options1, value='All'),
                    dcc.Graph(id="graph")
                ], className="card-body")
            ], className="card", style={'backgroundColor': 'green'})
        ], className="col-md-6"),

        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(id="pie_graph", options=options2, value='Status'),
                    dcc.Graph(id="pie")
                ], className="card-body")
            ], className="card", style={'backgroundColor': 'cyan'})
        ], className="col-md-6")
    ], className="row"),

    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(
                        options=options,
                        value="All",
                        id='picker'
                    ),
                    dcc.Graph(id='bar')
                ], className="card-body")
            ], className="card", style={'backgroundColor': 'yellow'})
        ], className="col-md-12")
    ], className="row")
])


# Bar Chart Callback
@app.callback(Output('bar', 'figure'), [Input('picker', 'value')])
def update_graph(type):
    if type == 'All':
        return {
            'data': [go.Bar(x=patients['State'], y=patients['Total'])],
            'layout': go.Layout(title="State Total Cases", plot_bgcolor="orange")
        }
    elif type == 'Hospitalized':
        return {
            'data': [go.Bar(x=patients['State'], y=patients['Hospitalized'])],
            'layout': go.Layout(title="Hospitalized Cases", plot_bgcolor="orange")
        }
    elif type == 'Recovered':
        return {
            'data': [go.Bar(x=patients['State'], y=patients['Recovered'])],
            'layout': go.Layout(title="Recovered Cases", plot_bgcolor="orange")
        }
    elif type == 'Deceased':
        return {
            'data': [go.Bar(x=patients['State'], y=patients['Deceased'])],
            'layout': go.Layout(title="Deceased Cases", plot_bgcolor="orange")
        }


# Line Chart Callback
@app.callback(Output('graph', 'figure'), [Input('plot-graph', 'value')])
def generate_graph(type):
    if type == "All":
        return {
            'data': [go.Scatter(x=patients['Status'], y=patients['Total'], mode='lines')],
            'layout': go.Layout(title="Total Commodities Count", plot_bgcolor="pink")
        }
    elif type == "Mask":
        return {
            'data': [go.Scatter(x=patients['Status'], y=patients['Mask'], mode='lines')],
            'layout': go.Layout(title="Mask Count", plot_bgcolor="pink")
        }
    elif type == "Oxygen":
        return {
            'data': [go.Scatter(x=patients['Status'], y=patients['Oxygen'], mode='lines')],
            'layout': go.Layout(title="Oxygen Count", plot_bgcolor="pink")
        }
    elif type == "Sanitizer":
        return {
            'data': [go.Scatter(x=patients['Status'], y=patients['Sanitizer'], mode='lines')],
            'layout': go.Layout(title="Sanitizer Count", plot_bgcolor="pink")
        }


# Pie Chart Callback
@app.callback(Output('pie', 'figure'), [Input('pie_graph', 'value')])
def generate_pie_graph(pie_graph):
    pie_chart = px.pie(data_frame=patients.head(10), names=pie_graph, hole=0.51)
    return pie_chart


if __name__ == '__main__':
    app.run(debug=True)