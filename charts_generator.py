
import matplotlib.pyplot as plt
import plotly.graph_objects as go

import pandas as pd


def examine_chart_gen(sheet):

    # print(sheet.head(5))

    # Create figure
    fig = go.Figure()

    # Add line + markers
    fig.add_trace(go.Scatter(
        x=sheet['Date'],
        y=sheet['Current Workflow'],
        mode='lines+markers',          # both line and points
        line=dict(color='blue', width=2),
        marker=dict(size=10, color='red', symbol='circle'),  # standout points
        name='Current Workflow'
    ))

    # x-axis padding
    min_date = sheet['Date'].min() - pd.Timedelta(days=2)
    max_date = sheet['Date'].max() + pd.Timedelta(days=2)
    fig.update_xaxes(range=[min_date, max_date])

    # layout
    fig.update_layout(
        title=dict(
        text='Current Workflow Over Time',
        x=0.5,           # center
        xanchor='center', 
        font=dict(size=20)
    ),
        xaxis=dict(
            title=dict(
            text='Date',
            font=dict(size=18)),
        title_standoff=40, 
        
    ),
    yaxis=dict(
        title=dict(
            text='Current Workflow',
            font=dict(size=18)),
        title_standoff=40,  
        
    ),
        template='plotly_white'
    )

    # fig.show()
    return fig

    