"""
E-commerce Sales Dashboard
A professional Streamlit dashboard for analyzing e-commerce sales data.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from data_loader import EcommerceDataLoader
from business_metrics import BusinessMetrics

# Page configuration
st.set_page_config(
    page_title="E-commerce Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f1f1f;
        margin-bottom: 0;
    }
    .kpi-card {
        background-color: #ffffff;
        padding: 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        height: 140px;
    }
    .kpi-label {
        font-size: 0.875rem;
        color: #6b7280;
        margin-bottom: 0.5rem;
    }
    .kpi-value {
        font-size: 2rem;
        font-weight: 700;
        color: #1f1f1f;
        margin-bottom: 0.25rem;
    }
    .kpi-trend {
        font-size: 0.875rem;
        font-weight: 600;
    }
    .trend-positive {
        color: #10b981;
    }
    .trend-negative {
        color: #ef4444;
    }
    .bottom-card {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
        height: 180px;
    }
    .bottom-card-value {
        font-size: 3rem;
        font-weight: 700;
        color: #1f1f1f;
        margin-bottom: 0.5rem;
    }
    .bottom-card-label {
        font-size: 1rem;
        color: #6b7280;
    }
    .stars {
        color: #fbbf24;
        font-size: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load and prepare all e-commerce data."""
    loader = EcommerceDataLoader(data_dir='ecommerce_data')
    datasets = loader.load_all_datasets()

    # Prepare data
    orders_prep = loader.prepare_orders_data()
    sales_all = loader.create_sales_dataset(orders_prep, status_filter='delivered')
    sales_all = loader.add_product_categories(sales_all)
    sales_all = loader.add_customer_info(sales_all, orders_prep)
    sales_all = loader.add_review_scores(sales_all)
    sales_all = loader.calculate_delivery_time(sales_all)
    sales_all['delivery_category'] = sales_all['delivery_days'].apply(
        loader.categorize_delivery_speed
    )

    return sales_all, orders_prep


def format_currency_short(value):
    """Format currency in short form (e.g., $300K, $2M)."""
    if value >= 1_000_000:
        return f"${value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"${value/1_000:.0f}K"
    else:
        return f"${value:.0f}"


def create_kpi_card(label, value, trend_value=None, is_percentage=False):
    """Create a KPI card with optional trend indicator."""
    trend_html = ""
    if trend_value is not None:
        trend_color = "trend-positive" if trend_value >= 0 else "trend-negative"
        trend_arrow = "↑" if trend_value >= 0 else "↓"
        trend_text = f"{abs(trend_value):.2f}%"
        trend_html = f'<div class="kpi-trend {trend_color}">{trend_arrow} {trend_text}</div>'

    if is_percentage:
        value_text = f"{value:.2f}%"
    elif isinstance(value, float):
        value_text = format_currency_short(value)
    else:
        value_text = f"{value:,}"

    html = f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value_text}</div>
        {trend_html}
    </div>
    """
    return html


def create_revenue_trend_chart(current_monthly, previous_monthly, current_year, previous_year):
    """Create revenue trend line chart comparing two periods."""
    fig = go.Figure()

    # Current period - solid line
    fig.add_trace(go.Scatter(
        x=current_monthly['month'],
        y=current_monthly['revenue'],
        mode='lines+markers',
        name=str(current_year),
        line=dict(color='#3b82f6', width=3),
        marker=dict(size=8)
    ))

    # Previous period - dashed line
    fig.add_trace(go.Scatter(
        x=previous_monthly['month'],
        y=previous_monthly['revenue'],
        mode='lines+markers',
        name=str(previous_year),
        line=dict(color='#9ca3af', width=2, dash='dash'),
        marker=dict(size=6)
    ))

    fig.update_layout(
        title="Monthly Revenue Trend",
        xaxis_title="Month",
        yaxis_title="Revenue",
        hovermode='x unified',
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        plot_bgcolor='white',
        height=400,
        margin=dict(l=0, r=0, t=40, b=0)
    )

    # Format y-axis with short currency
    fig.update_yaxes(
        tickformat='$,.0f',
        gridcolor='#e5e7eb',
        showgrid=True
    )

    fig.update_xaxes(
        tickmode='linear',
        tick0=1,
        dtick=1,
        gridcolor='#e5e7eb',
        showgrid=True
    )

    return fig


def create_category_chart(category_revenue):
    """Create top 10 categories bar chart with gradient."""
    top_10 = category_revenue.head(10).copy()

    # Create color gradient (light to dark blue)
    colors = [f'rgba(59, 130, 246, {0.3 + (i * 0.07)})' for i in range(len(top_10))]
    colors.reverse()  # Darker for higher values

    fig = go.Figure(go.Bar(
        y=top_10['product_category_name'],
        x=top_10['revenue'],
        orientation='h',
        marker=dict(color=colors),
        text=[format_currency_short(v) for v in top_10['revenue']],
        textposition='outside'
    ))

    fig.update_layout(
        title="Top 10 Product Categories by Revenue",
        xaxis_title="Revenue",
        yaxis_title="",
        plot_bgcolor='white',
        height=400,
        margin=dict(l=0, r=0, t=40, b=0),
        yaxis=dict(autorange="reversed")
    )

    fig.update_xaxes(
        gridcolor='#e5e7eb',
        showgrid=True
    )

    return fig


def create_state_map(state_revenue):
    """Create US choropleth map for revenue by state."""
    fig = px.choropleth(
        state_revenue,
        locations='customer_state',
        color='revenue',
        locationmode='USA-states',
        scope='usa',
        title='Revenue by State',
        color_continuous_scale='Blues',
        labels={'revenue': 'Revenue'}
    )

    fig.update_layout(
        height=400,
        margin=dict(l=0, r=0, t=40, b=0),
        geo=dict(bgcolor='rgba(0,0,0,0)')
    )

    return fig


def create_delivery_satisfaction_chart(delivery_reviews):
    """Create bar chart showing satisfaction vs delivery time."""
    # Ensure proper ordering
    category_order = ['1-3 days', '4-7 days', '8+ days']
    delivery_reviews = delivery_reviews.copy()
    delivery_reviews['delivery_category'] = pd.Categorical(
        delivery_reviews['delivery_category'],
        categories=category_order,
        ordered=True
    )
    delivery_reviews = delivery_reviews.sort_values('delivery_category')

    fig = go.Figure(go.Bar(
        x=delivery_reviews['delivery_category'],
        y=delivery_reviews['avg_review_score'],
        marker=dict(color='#3b82f6'),
        text=[f"{v:.2f}" for v in delivery_reviews['avg_review_score']],
        textposition='outside'
    ))

    fig.update_layout(
        title="Customer Satisfaction by Delivery Speed",
        xaxis_title="Delivery Time",
        yaxis_title="Average Review Score",
        plot_bgcolor='white',
        height=400,
        margin=dict(l=0, r=0, t=40, b=0),
        yaxis=dict(range=[0, 5])
    )

    fig.update_yaxes(
        gridcolor='#e5e7eb',
        showgrid=True
    )

    return fig


def main():
    """Main dashboard function."""
    # Load data
    sales_all, orders_prep = load_data()
    metrics = BusinessMetrics()

    # Get date range for filter
    min_date = sales_all['order_purchase_timestamp'].min().date()
    max_date = sales_all['order_purchase_timestamp'].max().date()

    # Header with title and date filter
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<h1 class="main-header">E-commerce Sales Dashboard</h1>',
                   unsafe_allow_html=True)

    with col2:
        date_range = st.date_input(
            "Date Range",
            value=(datetime(2023, 1, 1).date(), datetime(2023, 12, 31).date()),
            min_value=min_date,
            max_value=max_date,
            key="date_range"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Parse date range
    if len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date = date_range[0]
        end_date = max_date

    # Filter current period data
    sales_current = sales_all[
        (sales_all['order_purchase_timestamp'].dt.date >= start_date) &
        (sales_all['order_purchase_timestamp'].dt.date <= end_date)
    ]

    # Calculate comparison period (same length, previous year)
    days_diff = (end_date - start_date).days
    comp_end_date = start_date - timedelta(days=1)
    comp_start_date = comp_end_date - timedelta(days=days_diff)

    sales_comparison = sales_all[
        (sales_all['order_purchase_timestamp'].dt.date >= comp_start_date) &
        (sales_all['order_purchase_timestamp'].dt.date <= comp_end_date)
    ]

    # Calculate metrics
    comparison = metrics.compare_periods(sales_current, sales_comparison)

    # Calculate monthly revenue for both periods
    current_monthly = metrics.calculate_monthly_revenue(sales_current)
    if len(current_monthly) > 1:
        monthly_growth = metrics.calculate_average_mom_growth(current_monthly) * 100
    else:
        monthly_growth = 0.0

    # KPI Cards Row
    kpi_cols = st.columns(4)

    with kpi_cols[0]:
        st.markdown(
            create_kpi_card(
                "Total Revenue",
                comparison['revenue']['current'],
                comparison['revenue']['growth'] * 100
            ),
            unsafe_allow_html=True
        )

    with kpi_cols[1]:
        st.markdown(
            create_kpi_card(
                "Monthly Growth",
                monthly_growth,
                is_percentage=True
            ),
            unsafe_allow_html=True
        )

    with kpi_cols[2]:
        st.markdown(
            create_kpi_card(
                "Average Order Value",
                comparison['average_order_value']['current'],
                comparison['average_order_value']['growth'] * 100
            ),
            unsafe_allow_html=True
        )

    with kpi_cols[3]:
        st.markdown(
            create_kpi_card(
                "Total Orders",
                int(comparison['orders']['current']),
                comparison['orders']['growth'] * 100
            ),
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts Grid (2x2)
    chart_row1 = st.columns(2)
    chart_row2 = st.columns(2)

    # Row 1, Col 1: Revenue Trend
    with chart_row1[0]:
        previous_monthly = metrics.calculate_monthly_revenue(sales_comparison)
        current_year = sales_current['year'].iloc[0] if len(sales_current) > 0 else 2023
        previous_year = sales_comparison['year'].iloc[0] if len(sales_comparison) > 0 else 2022

        fig_revenue = create_revenue_trend_chart(
            current_monthly, previous_monthly, current_year, previous_year
        )
        st.plotly_chart(fig_revenue, use_container_width=True)

    # Row 1, Col 2: Top Categories
    with chart_row1[1]:
        category_revenue = metrics.calculate_category_revenue(sales_current)
        fig_categories = create_category_chart(category_revenue)
        st.plotly_chart(fig_categories, use_container_width=True)

    # Row 2, Col 1: State Map
    with chart_row2[0]:
        state_revenue = metrics.calculate_state_revenue(sales_current)
        fig_map = create_state_map(state_revenue)
        st.plotly_chart(fig_map, use_container_width=True)

    # Row 2, Col 2: Delivery Satisfaction
    with chart_row2[1]:
        delivery_reviews = metrics.calculate_delivery_speed_review_scores(
            sales_current.dropna(subset=['delivery_category', 'review_score']),
            delivery_category_col='delivery_category'
        )
        fig_delivery = create_delivery_satisfaction_chart(delivery_reviews)
        st.plotly_chart(fig_delivery, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Bottom Row: 2 Cards
    bottom_cols = st.columns(2)

    with bottom_cols[0]:
        # Average Delivery Time
        delivery_metrics_current = metrics.calculate_delivery_metrics(
            sales_current.dropna(subset=['delivery_days'])
        )
        delivery_metrics_comparison = metrics.calculate_delivery_metrics(
            sales_comparison.dropna(subset=['delivery_days'])
        )

        avg_delivery = delivery_metrics_current['average_delivery_days']
        avg_delivery_prev = delivery_metrics_comparison['average_delivery_days']
        delivery_trend = ((avg_delivery - avg_delivery_prev) / avg_delivery_prev) * 100

        trend_color = "trend-negative" if delivery_trend >= 0 else "trend-positive"
        trend_arrow = "↑" if delivery_trend >= 0 else "↓"

        st.markdown(f"""
        <div class="bottom-card">
            <div class="bottom-card-value">{avg_delivery:.1f} days</div>
            <div class="bottom-card-label">Average Delivery Time</div>
            <div class="kpi-trend {trend_color}">{trend_arrow} {abs(delivery_trend):.2f}%</div>
        </div>
        """, unsafe_allow_html=True)

    with bottom_cols[1]:
        # Review Score
        avg_review = metrics.calculate_average_review_score(
            sales_current.dropna(subset=['review_score'])
        )

        # Generate stars
        full_stars = int(avg_review)
        stars_html = "★" * full_stars + "☆" * (5 - full_stars)

        st.markdown(f"""
        <div class="bottom-card">
            <div class="bottom-card-value">{avg_review:.2f}</div>
            <div class="stars">{stars_html}</div>
            <div class="bottom-card-label">Average Review Score</div>
        </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
