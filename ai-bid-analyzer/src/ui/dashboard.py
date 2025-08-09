from flask import Flask, render_template
import pandas as pd
import plotly.express as px

def render_dashboard(analyses, comparisons):
    app = Flask(__name__)

    @app.route('/')
    def dashboard():
        # Convert analyses and comparisons to DataFrames for visualization
        analyses_df = pd.DataFrame(analyses)
        comparisons_df = pd.DataFrame(comparisons)

        # Create visualizations using Plotly
        analyses_fig = px.bar(analyses_df, x='section', y='value', title='Analysis Results')
        comparisons_fig = px.line(comparisons_df, x='proposal', y='difference', title='Proposal Comparisons')

        # Render the dashboard template with the figures
        return render_template('dashboard.html', analyses_fig=analyses_fig.to_html(full_html=False), comparisons_fig=comparisons_fig.to_html(full_html=False))

    if __name__ == '__main__':
        app.run(debug=True)