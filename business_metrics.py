"""
Business Metrics Module for E-commerce Analysis

This module contains functions to calculate key business metrics
such as revenue, growth rates, order values, and customer experience metrics.
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple, Optional


class BusinessMetrics:
    """
    Calculates business metrics for e-commerce analysis.
    """

    @staticmethod
    def calculate_total_revenue(sales_data: pd.DataFrame) -> float:
        """
        Calculate total revenue from sales data.

        Args:
            sales_data (pd.DataFrame): Sales dataframe with 'price' column

        Returns:
            float: Total revenue
        """
        return sales_data['price'].sum()

    @staticmethod
    def calculate_revenue_growth(
        current_revenue: float,
        previous_revenue: float
    ) -> float:
        """
        Calculate revenue growth rate between two periods.

        Args:
            current_revenue (float): Revenue for current period
            previous_revenue (float): Revenue for previous period

        Returns:
            float: Growth rate as decimal (e.g., 0.15 for 15% growth)
        """
        if previous_revenue == 0:
            return 0.0

        return (current_revenue - previous_revenue) / previous_revenue

    @staticmethod
    def calculate_average_order_value(sales_data: pd.DataFrame) -> float:
        """
        Calculate average order value.

        Args:
            sales_data (pd.DataFrame): Sales dataframe with 'order_id' and 'price'

        Returns:
            float: Average order value
        """
        order_totals = sales_data.groupby('order_id')['price'].sum()
        return order_totals.mean()

    @staticmethod
    def calculate_total_orders(sales_data: pd.DataFrame) -> int:
        """
        Calculate total number of unique orders.

        Args:
            sales_data (pd.DataFrame): Sales dataframe with 'order_id'

        Returns:
            int: Total number of unique orders
        """
        return sales_data['order_id'].nunique()

    @staticmethod
    def calculate_monthly_revenue(sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate revenue by month.

        Args:
            sales_data (pd.DataFrame): Sales dataframe with 'year', 'month', and 'price'

        Returns:
            pd.DataFrame: Revenue by year and month
        """
        monthly_revenue = (
            sales_data.groupby(['year', 'month'])['price']
            .sum()
            .reset_index()
            .rename(columns={'price': 'revenue'})
        )

        return monthly_revenue

    @staticmethod
    def calculate_mom_growth(monthly_revenue: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate month-over-month growth rate.

        Args:
            monthly_revenue (pd.DataFrame): Dataframe with monthly revenue

        Returns:
            pd.DataFrame: Monthly revenue with growth rate column
        """
        monthly_revenue = monthly_revenue.copy()
        monthly_revenue = monthly_revenue.sort_values(['year', 'month'])
        monthly_revenue['mom_growth'] = monthly_revenue['revenue'].pct_change()

        return monthly_revenue

    @staticmethod
    def calculate_average_mom_growth(monthly_revenue: pd.DataFrame) -> float:
        """
        Calculate average month-over-month growth rate.

        Args:
            monthly_revenue (pd.DataFrame): Dataframe with 'revenue' column

        Returns:
            float: Average MoM growth rate
        """
        growth_rates = monthly_revenue['revenue'].pct_change()
        return growth_rates.mean()

    @staticmethod
    def calculate_category_revenue(sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate revenue by product category.

        Args:
            sales_data (pd.DataFrame): Sales data with 'product_category_name' and 'price'

        Returns:
            pd.DataFrame: Revenue by category, sorted descending
        """
        category_revenue = (
            sales_data.groupby('product_category_name')['price']
            .sum()
            .reset_index()
            .rename(columns={'price': 'revenue'})
            .sort_values('revenue', ascending=False)
        )

        return category_revenue

    @staticmethod
    def calculate_state_revenue(sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate revenue by customer state.

        Args:
            sales_data (pd.DataFrame): Sales data with 'customer_state' and 'price'

        Returns:
            pd.DataFrame: Revenue by state, sorted descending
        """
        state_revenue = (
            sales_data.groupby('customer_state')['price']
            .sum()
            .reset_index()
            .rename(columns={'price': 'revenue'})
            .sort_values('revenue', ascending=False)
        )

        return state_revenue

    @staticmethod
    def calculate_average_review_score(sales_data: pd.DataFrame) -> float:
        """
        Calculate average review score.

        Args:
            sales_data (pd.DataFrame): Sales data with 'review_score'

        Returns:
            float: Average review score
        """
        return sales_data['review_score'].mean()

    @staticmethod
    def calculate_review_distribution(sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate distribution of review scores.

        Args:
            sales_data (pd.DataFrame): Sales data with 'review_score'

        Returns:
            pd.DataFrame: Review score distribution with counts and percentages
        """
        review_dist = (
            sales_data['review_score']
            .value_counts()
            .reset_index()
            .rename(columns={'index': 'review_score', 'review_score': 'count'})
            .sort_values('review_score')
        )

        review_dist['percentage'] = review_dist['count'] / review_dist['count'].sum()

        return review_dist

    @staticmethod
    def calculate_delivery_metrics(sales_data: pd.DataFrame) -> Dict[str, float]:
        """
        Calculate delivery-related metrics.

        Args:
            sales_data (pd.DataFrame): Sales data with 'delivery_days'

        Returns:
            Dict[str, float]: Dictionary of delivery metrics
        """
        metrics = {
            'average_delivery_days': sales_data['delivery_days'].mean(),
            'median_delivery_days': sales_data['delivery_days'].median(),
            'min_delivery_days': sales_data['delivery_days'].min(),
            'max_delivery_days': sales_data['delivery_days'].max()
        }

        return metrics

    @staticmethod
    def calculate_delivery_speed_review_scores(
        sales_data: pd.DataFrame,
        delivery_category_col: str = 'delivery_category'
    ) -> pd.DataFrame:
        """
        Calculate average review score by delivery speed category.

        Args:
            sales_data (pd.DataFrame): Sales data with delivery category and review scores
            delivery_category_col (str): Name of delivery category column

        Returns:
            pd.DataFrame: Average review score by delivery category
        """
        # Remove duplicates to avoid counting the same order multiple times
        unique_orders = sales_data.drop_duplicates(subset='order_id')

        delivery_reviews = (
            unique_orders.groupby(delivery_category_col)['review_score']
            .mean()
            .reset_index()
            .rename(columns={'review_score': 'avg_review_score'})
        )

        return delivery_reviews

    @staticmethod
    def calculate_order_status_distribution(orders_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate distribution of order statuses.

        Args:
            orders_data (pd.DataFrame): Orders data with 'order_status'

        Returns:
            pd.DataFrame: Order status distribution with counts and percentages
        """
        status_dist = (
            orders_data['order_status']
            .value_counts()
            .reset_index()
            .rename(columns={'index': 'order_status', 'order_status': 'count'})
        )

        status_dist['percentage'] = status_dist['count'] / status_dist['count'].sum()

        return status_dist

    @staticmethod
    def compare_periods(
        current_data: pd.DataFrame,
        previous_data: pd.DataFrame
    ) -> Dict[str, Dict[str, float]]:
        """
        Compare key metrics between two periods.

        Args:
            current_data (pd.DataFrame): Sales data for current period
            previous_data (pd.DataFrame): Sales data for previous period

        Returns:
            Dict[str, Dict[str, float]]: Comparison metrics
        """
        current_revenue = BusinessMetrics.calculate_total_revenue(current_data)
        previous_revenue = BusinessMetrics.calculate_total_revenue(previous_data)

        current_orders = BusinessMetrics.calculate_total_orders(current_data)
        previous_orders = BusinessMetrics.calculate_total_orders(previous_data)

        current_aov = BusinessMetrics.calculate_average_order_value(current_data)
        previous_aov = BusinessMetrics.calculate_average_order_value(previous_data)

        comparison = {
            'revenue': {
                'current': current_revenue,
                'previous': previous_revenue,
                'growth': BusinessMetrics.calculate_revenue_growth(
                    current_revenue, previous_revenue
                )
            },
            'orders': {
                'current': current_orders,
                'previous': previous_orders,
                'growth': BusinessMetrics.calculate_revenue_growth(
                    current_orders, previous_orders
                )
            },
            'average_order_value': {
                'current': current_aov,
                'previous': previous_aov,
                'growth': BusinessMetrics.calculate_revenue_growth(
                    current_aov, previous_aov
                )
            }
        }

        return comparison

    @staticmethod
    def format_currency(amount: float) -> str:
        """
        Format number as currency.

        Args:
            amount (float): Amount to format

        Returns:
            str: Formatted currency string
        """
        return f"${amount:,.2f}"

    @staticmethod
    def format_percentage(rate: float) -> str:
        """
        Format decimal as percentage.

        Args:
            rate (float): Rate to format (e.g., 0.15 for 15%)

        Returns:
            str: Formatted percentage string
        """
        return f"{rate * 100:.2f}%"
