"""
Visualization Module for Credit Card Analytics
Creates interactive Plotly charts
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

class CreditCardVisualizations:
    """Create interactive visualizations for credit card data"""
    
    def __init__(self, df):
        self.df = df
        self.color_palette = px.colors.qualitative.Set3
        
    def transaction_trends_over_time(self):
        """Line chart showing transaction trends over time"""
        df_time = self.df.groupby('Week_Start_Date').agg({
            'Total_Trans_Amt': 'sum',
            'Total_Trans_Vol': 'sum',
            'Interest_Earned': 'sum'
        }).reset_index()
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Total Transaction Amount Over Time', 
                          'Total Transaction Volume Over Time'),
            vertical_spacing=0.15
        )
        
        fig.add_trace(
            go.Scatter(x=df_time['Week_Start_Date'], 
                      y=df_time['Total_Trans_Amt'],
                      name='Transaction Amount',
                      line=dict(color='#1f77b4', width=2),
                      fill='tozeroy'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(x=df_time['Week_Start_Date'], 
                      y=df_time['Total_Trans_Vol'],
                      name='Transaction Volume',
                      line=dict(color='#ff7f0e', width=2),
                      fill='tozeroy'),
            row=2, col=1
        )
        
        fig.update_layout(
            height=600,
            showlegend=True,
            title_text="Transaction History Trends",
            hovermode='x unified'
        )
        
        fig.update_xaxes(title_text="Date", row=2, col=1)
        fig.update_yaxes(title_text="Amount ($)", row=1, col=1)
        fig.update_yaxes(title_text="Volume", row=2, col=1)
        
        return fig
    
    def spending_by_category(self):
        """Pie chart showing spending distribution by expense type"""
        category_spending = self.df.groupby('Exp Type')['Total_Trans_Amt'].sum().reset_index()
        category_spending = category_spending.sort_values('Total_Trans_Amt', ascending=False)
        
        fig = px.pie(
            category_spending,
            values='Total_Trans_Amt',
            names='Exp Type',
            title='Spending Distribution by Category',
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Amount: $%{value:,.0f}<br>Percentage: %{percent}<extra></extra>'
        )
        
        fig.update_layout(height=500)
        
        return fig
    
    def payment_behavior_analysis(self):
        """Bar chart analyzing payment behavior"""
        payment_stats = self.df.groupby('Payment_Status').agg({
            'Client_Num': 'count',
            'Total_Trans_Amt': 'sum',
            'Interest_Earned': 'sum'
        }).reset_index()
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=payment_stats['Payment_Status'],
            y=payment_stats['Client_Num'],
            name='Number of Customers',
            marker_color='lightblue',
            text=payment_stats['Client_Num'],
            textposition='auto',
        ))
        
        fig.update_layout(
            title='Customer Payment Behavior',
            xaxis_title='Payment Status',
            yaxis_title='Number of Customers',
            height=400,
            showlegend=False
        )
        
        return fig
    
    def credit_utilization_distribution(self):
        """Histogram of credit utilization ratios"""
        fig = px.histogram(
            self.df,
            x='Avg_Utilization_Ratio',
            nbins=50,
            title='Credit Utilization Distribution',
            labels={'Avg_Utilization_Ratio': 'Utilization Ratio'},
            color_discrete_sequence=['#2ca02c']
        )
        
        fig.add_vline(
            x=self.df['Avg_Utilization_Ratio'].mean(),
            line_dash="dash",
            line_color="red",
            annotation_text=f"Mean: {self.df['Avg_Utilization_Ratio'].mean():.2f}",
            annotation_position="top right"
        )
        
        fig.update_layout(
            xaxis_title='Credit Utilization Ratio',
            yaxis_title='Number of Customers',
            height=400
        )
        
        return fig
    
    def demographic_analysis(self):
        """Stacked bar chart for demographic analysis"""
        demo_data = self.df.groupby(['Age_Group', 'Gender'])['Total_Trans_Amt'].sum().reset_index()
        
        fig = px.bar(
            demo_data,
            x='Age_Group',
            y='Total_Trans_Amt',
            color='Gender',
            title='Transaction Amount by Age Group and Gender',
            labels={'Total_Trans_Amt': 'Transaction Amount ($)', 'Age_Group': 'Age Group'},
            barmode='group',
            color_discrete_map={'M': '#1f77b4', 'F': '#ff7f0e'}
        )
        
        fig.update_layout(height=450)
        
        return fig
    
    def card_category_performance(self):
        """Comparison of card categories"""
        card_stats = self.df.groupby('Card_Category').agg({
            'Client_Num': 'count',
            'Total_Trans_Amt': 'sum',
            'Interest_Earned': 'sum',
            'Annual_Fees': 'sum'
        }).reset_index()
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Total Revenue by Card Type', 
                          'Customer Distribution by Card Type'),
            specs=[[{"type": "bar"}, {"type": "pie"}]]
        )
        
        fig.add_trace(
            go.Bar(x=card_stats['Card_Category'], 
                   y=card_stats['Total_Trans_Amt'],
                   name='Transaction Amount',
                   marker_color='indianred'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Pie(labels=card_stats['Card_Category'], 
                   values=card_stats['Client_Num'],
                   name='Customers'),
            row=1, col=2
        )
        
        fig.update_layout(height=400, showlegend=False)
        
        return fig
    
    def quarterly_performance(self):
        """Quarterly performance comparison"""
        quarterly = self.df.groupby('Qtr').agg({
            'Total_Trans_Amt': 'sum',
            'Total_Trans_Vol': 'sum',
            'Interest_Earned': 'sum'
        }).reset_index()
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=quarterly['Qtr'],
            y=quarterly['Total_Trans_Amt'],
            name='Transaction Amount',
            marker_color='#3498db'
        ))
        
        fig.add_trace(go.Scatter(
            x=quarterly['Qtr'],
            y=quarterly['Interest_Earned'],
            name='Interest Earned',
            yaxis='y2',
            line=dict(color='#e74c3c', width=3)
        ))
        
        fig.update_layout(
            title='Quarterly Performance Overview',
            xaxis_title='Quarter',
            yaxis_title='Transaction Amount ($)',
            yaxis2=dict(title='Interest Earned ($)', overlaying='y', side='right'),
            height=450,
            hovermode='x unified'
        )
        
        return fig
    
    def income_spending_correlation(self):
        """Scatter plot showing income vs spending correlation"""
        income_data = self.df.groupby('Client_Num').agg({
            'Income': 'first',
            'Total_Trans_Amt': 'sum',
            'Card_Category': 'first',
            'Avg_Utilization_Ratio': 'mean'
        }).reset_index()
        
        fig = px.scatter(
            income_data,
            x='Income',
            y='Total_Trans_Amt',
            color='Card_Category',
            size='Avg_Utilization_Ratio',
            title='Income vs Total Spending Correlation',
            labels={
                'Income': 'Annual Income ($)',
                'Total_Trans_Amt': 'Total Transaction Amount ($)',
                'Avg_Utilization_Ratio': 'Utilization Ratio'
            },
            hover_data=['Card_Category'],
            opacity=0.6
        )
        
        fig.update_layout(height=500)
        
        return fig


if __name__ == "__main__":
    # Test visualizations
    from data_processing import get_processed_data
    
    df = get_processed_data()
    viz = CreditCardVisualizations(df)
    
    # Create and show a sample visualization
    fig = viz.transaction_trends_over_time()
    fig.show()
