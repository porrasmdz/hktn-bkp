from flask import render_template
import pandas as pd
import plotly.express as px

def create_table(data):
    df = pd.DataFrame(data)
    return render_template('table.html', table=df.to_html(classes='data'))

def create_chart(data, x_col, y_col):
    fig = px.bar(data, x=x_col, y=y_col)
    return fig.to_html(full_html=False)

def create_alert(message, alert_type='info'):
    return render_template('alert.html', message=message, alert_type=alert_type)