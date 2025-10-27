"""
Interactive Dashboard for Credit Card Analytics
Built with Dash and Plotly
"""

import dash
from dash import dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
import pandas as pd
from visualizations import CreditCardVisualizations
from data_processing import get_processed_data

# Initialize the Dash app
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)

# Load data
df = get_processed_data()
viz = CreditCardVisualizations(df)

# Calculate KPIs
total_transactions = df['Total_Trans_Amt'].sum()
total_customers = df['Client_Num'].nunique()
avg_transaction = df['Total_Trans_Amt'].mean()
total_interest = df['Interest_Earned'].sum()
delinquency_rate = (df['Delinquent_Acc'].sum() / len(df)) * 100

# App layout
app.layout = dbc.Container([
    # Header
    dbc.Row([
        dbc.Col([
            html.H1("💳 Credit Card Analytics Dashboard", 
                   className="text-center mb-4 mt-4",
                   style={'color': '#2c3e50', 'fontWeight': 'bold'})
        ])
    ]),
    
    # KPI Cards
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Total Transactions", className="card-title"),
                    html.H3(f"${total_transactions:,.0f}", 
                           style={'color': '#3498db', 'fontWeight': 'bold'})
                ])
            ], className="shadow-sm mb-3")
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Total Customers", className="card-title"),
                    html.H3(f"{total_customers:,}", 
                           style={'color': '#2ecc71', 'fontWeight': 'bold'})
                ])
            ], className="shadow-sm mb-3")
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Avg Transaction", className="card-title"),
                    html.H3(f"${avg_transaction:,.0f}", 
                           style={'color': '#f39c12', 'fontWeight': 'bold'})
                ])
            ], className="shadow-sm mb-3")
        ], width=3),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Interest Earned", className="card-title"),
                    html.H3(f"${total_interest:,.0f}", 
                           style={'color': '#e74c3c', 'fontWeight': 'bold'})
                ])
            ], className="shadow-sm mb-3")
        ], width=3),
    ], className="mb-4"),
    
    # Filters
    dbc.Row([
        dbc.Col([
            html.Label("Filter by Card Category:", style={'fontWeight': 'bold'}),
            dcc.Dropdown(
                id='card-category-filter',
                options=[{'label': 'All', 'value': 'All'}] + 
                        [{'label': cat, 'value': cat} for cat in df['Card_Category'].unique()],
                value='All',
                clearable=False,
                className="mb-3"
            )
        ], width=4),
        
        dbc.Col([
            html.Label("Filter by Quarter:", style={'fontWeight': 'bold'}),
            dcc.Dropdown(
                id='quarter-filter',
                options=[{'label': 'All', 'value': 'All'}] + 
                        [{'label': qtr, 'value': qtr} for qtr in df['Qtr'].unique()],
                value='All',
                clearable=False,
                className="mb-3"
            )
        ], width=4),
        
        dbc.Col([
            html.Label("Filter by Gender:", style={'fontWeight': 'bold'}),
            dcc.Dropdown(
                id='gender-filter',
                options=[{'label': 'All', 'value': 'All'}] + 
                        [{'label': gender, 'value': gender} for gender in df['Gender'].unique()],
                value='All',
                clearable=False,
                className="mb-3"
            )
        ], width=4),
    ]),
    
    # Charts Row 1
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='transaction-trends', figure=viz.transaction_trends_over_time())
                ])
            ], className="shadow-sm")
        ], width=8),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='spending-category', figure=viz.spending_by_category())
                ])
            ], className="shadow-sm")
        ], width=4),
    ], className="mb-4"),
    
    # Charts Row 2
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='demographic-analysis', figure=viz.demographic_analysis())
                ])
            ], className="shadow-sm")
        ], width=6),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='payment-behavior', figure=viz.payment_behavior_analysis())
                ])
            ], className="shadow-sm")
        ], width=6),
    ], className="mb-4"),
    
    # Charts Row 3
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='utilization-dist', figure=viz.credit_utilization_distribution())
                ])
            ], className="shadow-sm")
        ], width=6),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='quarterly-performance', figure=viz.quarterly_performance())
                ])
            ], className="shadow-sm")
        ], width=6),
    ], className="mb-4"),
    
    # Charts Row 4
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='card-performance', figure=viz.card_category_performance())
                ])
            ], className="shadow-sm")
        ], width=6),
        
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    dcc.Graph(id='income-correlation', figure=viz.income_spending_correlation())
                ])
            ], className="shadow-sm")
        ], width=6),
    ], className="mb-4"),
    
    # Footer
    dbc.Row([
        dbc.Col([
            html.Hr(),
            html.P("Credit Card Analytics Dashboard | Data Engineering Project",
                  className="text-center text-muted",
                  style={'fontSize': '14px'})
        ])
    ])
    
], fluid=True, style={'backgroundColor': '#f8f9fa'})


# Callbacks for interactivity
@app.callback(
    [Output('transaction-trends', 'figure'),
     Output('spending-category', 'figure'),
     Output('demographic-analysis', 'figure'),
     Output('payment-behavior', 'figure')],
    [Input('card-category-filter', 'value'),
     Input('quarter-filter', 'value'),
     Input('gender-filter', 'value')]
)
def update_charts(card_category, quarter, gender):
    """Update charts based on filter selections"""
    filtered_df = df.copy()
    
    # Apply filters
    if card_category != 'All':
        filtered_df = filtered_df[filtered_df['Card_Category'] == card_category]
    
    if quarter != 'All':
        filtered_df = filtered_df[filtered_df['Qtr'] == quarter]
    
    if gender != 'All':
        filtered_df = filtered_df[filtered_df['Gender'] == gender]
    
    # Create new visualizations with filtered data
    viz_filtered = CreditCardVisualizations(filtered_df)
    
    return (
        viz_filtered.transaction_trends_over_time(),
        viz_filtered.spending_by_category(),
        viz_filtered.demographic_analysis(),
        viz_filtered.payment_behavior_analysis()
    )


if __name__ == '__main__':
    app.run_server(debug=True, port=8050)
