from dash import Dash, dcc, html
from dash.dependencies import Input, Output

def calcula_meses(idade):
    if idade is None:
        return ''
    return idade * 12


app = Dash(__name__)
app.layout = html.Div([
    # input de idade
    html.Label('Idade'),
    dcc.Input(id='idade', type='number', value=0),
    # botão de submeter
    html.Button('Submeter', id='botao-submeter'),
    # output de meses
    html.Div(id='output-meses')
])

@app.callback(
    output=Output('output-meses', 'children'),
    inputs=Input('idade', 'value'),
    prevent_initial_call=True
)
def update_output(idade):
    return f'{calcula_meses(idade)} meses'

app.run(debug=True)