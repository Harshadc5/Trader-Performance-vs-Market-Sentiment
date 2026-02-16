"""
Trader Behavior Analysis Dashboard
Interactive Streamlit app for exploring Fear & Greed Index impact on trading

Run with: streamlit run dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Trader Behavior Analysis",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="main-header"> Trader Behavior Analysis Dashboard</div>', unsafe_allow_html=True)
st.markdown("**Analyzing the Impact of Fear & Greed Index on Trading Performance**")
st.markdown("---")

# Load data function
@st.cache_data
def load_data():
    try:
        # Load datasets
        fear_greed_df = pd.read_csv('fear_greed_index.csv')
        historical_df = pd.read_csv('historical_data.csv')
        
        # Process dates
        fear_greed_df['date'] = pd.to_datetime(fear_greed_df['date'])
        historical_df['Timestamp IST'] = pd.to_datetime(historical_df['Timestamp IST'], format='%d-%m-%Y %H:%M')
        historical_df['date'] = pd.to_datetime(historical_df['Timestamp IST'].dt.date)
        
        # Calculate daily metrics
        daily_metrics = historical_df.groupby(['Account', 'date']).agg({
            'Closed PnL': 'sum',
            'Size USD': ['mean', 'sum'],
            'Fee': 'sum',
            'Trade ID': 'count',
        }).reset_index()
        
        daily_metrics.columns = ['Account', 'date', 'daily_pnl', 'avg_trade_size', 
                                 'total_volume', 'total_fees', 'num_trades']
        
        daily_metrics['net_pnl'] = daily_metrics['daily_pnl'] - daily_metrics['total_fees']
        
        # Merge with sentiment
        merged_df = daily_metrics.merge(fear_greed_df[['date', 'value', 'classification']], 
                                        on='date', how='inner')
        
        merged_df['sentiment_binary'] = merged_df['classification'].apply(
            lambda x: 'Fear' if x in ['Fear', 'Extreme Fear'] else (
                'Greed' if x in ['Greed', 'Extreme Greed'] else 'Neutral'
            )
        )
        
        return fear_greed_df, historical_df, merged_df
    
    except FileNotFoundError as e:
        st.error(f"Error loading data: {e}")
        st.info("Please ensure 'fear_greed_index.csv' and 'historical_data.csv' are in the same directory.")
        return None, None, None

# Load data
fear_greed_df, historical_df, merged_df = load_data()

if merged_df is not None:
    
    # Sidebar filters
    st.sidebar.header("🎛️ Filters")
    
    # Date range filter
    min_date = merged_df['date'].min()
    max_date = merged_df['date'].max()
    
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    # Sentiment filter
    sentiment_filter = st.sidebar.multiselect(
        "Select Sentiment",
        options=['Fear', 'Neutral', 'Greed'],
        default=['Fear', 'Greed']
    )
    
    # Apply filters
    if len(date_range) == 2:
        filtered_df = merged_df[
            (merged_df['date'] >= pd.to_datetime(date_range[0])) &
            (merged_df['date'] <= pd.to_datetime(date_range[1])) &
            (merged_df['sentiment_binary'].isin(sentiment_filter))
        ]
    else:
        filtered_df = merged_df[merged_df['sentiment_binary'].isin(sentiment_filter)]
    
    # Key Metrics Row
    st.header("📈 Key Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_pnl = filtered_df['net_pnl'].sum()
        st.metric("Total Net PnL", f"${total_pnl:,.2f}")
    
    with col2:
        avg_win_rate = (filtered_df['net_pnl'] > 0).sum() / len(filtered_df) * 100 if len(filtered_df) > 0 else 0
        st.metric("Overall Win Rate", f"{avg_win_rate:.1f}%")
    
    with col3:
        total_trades = filtered_df['num_trades'].sum()
        st.metric("Total Trades", f"{total_trades:,.0f}")
    
    with col4:
        unique_traders = filtered_df['Account'].nunique()
        st.metric("Active Traders", f"{unique_traders}")
    
    st.markdown("---")
    
    # Two column layout
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.subheader("💰 PnL Distribution by Sentiment")
        
        # Box plot
        fig_box = px.box(
            filtered_df,
            x='sentiment_binary',
            y='net_pnl',
            color='sentiment_binary',
            color_discrete_map={'Fear': '#d62728', 'Greed': '#2ca02c', 'Neutral': '#ff7f0e'},
            labels={'sentiment_binary': 'Sentiment', 'net_pnl': 'Net PnL ($)'}
        )
        fig_box.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig_box, use_container_width=True)
    
    with col_right:
        st.subheader("📊 Performance Comparison")
        
        # Bar chart
        performance_stats = filtered_df.groupby('sentiment_binary').agg({
            'net_pnl': 'mean',
            'num_trades': 'mean'
        }).reset_index()
        
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            x=performance_stats['sentiment_binary'],
            y=performance_stats['net_pnl'],
            name='Avg Net PnL',
            marker_color=['#d62728' if s == 'Fear' else '#2ca02c' if s == 'Greed' else '#ff7f0e' 
                         for s in performance_stats['sentiment_binary']]
        ))
        fig_bar.update_layout(
            yaxis_title='Average Net PnL ($)',
            xaxis_title='Sentiment',
            height=400,
            showlegend=False
        )
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Time series
    st.subheader("📅 Sentiment & Performance Over Time")
    
    # Aggregate by date
    daily_agg = filtered_df.groupby('date').agg({
        'net_pnl': 'sum'
    }).reset_index()
    
    # Merge sentiment for color coding
    daily_agg = daily_agg.merge(
        fear_greed_df[['date', 'value', 'classification']], 
        on='date', 
        how='left'
    )
    
    fig_time = go.Figure()
    
    # PnL line
    fig_time.add_trace(go.Scatter(
        x=daily_agg['date'],
        y=daily_agg['net_pnl'].cumsum(),
        mode='lines',
        name='Cumulative PnL',
        line=dict(color='blue', width=2),
        yaxis='y1'
    ))
    
    # Sentiment line
    fig_time.add_trace(go.Scatter(
        x=daily_agg['date'],
        y=daily_agg['value'],
        mode='lines',
        name='Sentiment Value',
        line=dict(color='orange', width=1.5, dash='dash'),
        yaxis='y2'
    ))
    
    fig_time.update_layout(
        yaxis=dict(title='Cumulative PnL ($)', side='left'),
        yaxis2=dict(title='Sentiment Value', overlaying='y', side='right'),
        xaxis_title='Date',
        height=400,
        hovermode='x unified'
    )
    
    st.plotly_chart(fig_time, use_container_width=True)
    
    # Statistics table
    st.subheader("📋 Detailed Statistics by Sentiment")
    
    stats_table = filtered_df.groupby('sentiment_binary').agg({
        'net_pnl': ['mean', 'median', 'std', 'sum'],
        'num_trades': ['mean', 'sum'],
        'avg_trade_size': 'mean',
        'Account': 'count'
    }).round(2)
    
    stats_table.columns = ['Avg PnL', 'Median PnL', 'PnL Std', 'Total PnL', 
                          'Avg Trades/Day', 'Total Trades', 'Avg Trade Size', 'Observations']
    
    st.dataframe(stats_table, use_container_width=True)
    
    # Trader leaderboard
    st.subheader("🏆 Top Performers")
    
    trader_performance = filtered_df.groupby('Account').agg({
        'net_pnl': 'sum',
        'num_trades': 'sum'
    }).reset_index()
    
    trader_performance = trader_performance.sort_values('net_pnl', ascending=False).head(10)
    trader_performance['Account'] = trader_performance['Account'].str[:10] + '...'  # Truncate for display
    trader_performance.columns = ['Account', 'Total PnL', 'Total Trades']
    
    st.dataframe(
        trader_performance.style.format({
            'Total PnL': '${:,.2f}',
            'Total Trades': '{:,.0f}'
        }),
        use_container_width=True
    )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    **📊 Trader Behavior Analysis Dashboard**  
    Built with Streamlit | Data: Fear & Greed Index + Historical Trading Data  
    *For Primetrade.ai Junior Data Scientist Position*
    """)
    
    # Download section
    st.sidebar.markdown("---")
    st.sidebar.header("📥 Download Data")
    
    csv = filtered_df.to_csv(index=False)
    st.sidebar.download_button(
        label="Download Filtered Data (CSV)",
        data=csv,
        file_name='filtered_trading_data.csv',
        mime='text/csv'
    )

else:
    st.warning("⚠️ Please ensure data files are available in the same directory.")
    st.info("""
    Required files:
    - fear_greed_index.csv
    - historical_data.csv
    """)
