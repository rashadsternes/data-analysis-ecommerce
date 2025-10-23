"""
Data Loader Module for E-commerce Analysis

This module handles loading, processing, and cleaning of e-commerce datasets.
It provides utilities for reading CSV files and preparing data for analysis.
"""

import pandas as pd
from typing import Dict, Tuple, Optional


class EcommerceDataLoader:
    """
    Handles loading and initial processing of e-commerce datasets.

    Attributes:
        data_dir (str): Directory path containing the data files
        orders (pd.DataFrame): Orders dataset
        order_items (pd.DataFrame): Order items dataset
        products (pd.DataFrame): Products dataset
        customers (pd.DataFrame): Customers dataset
        reviews (pd.DataFrame): Reviews dataset
    """

    def __init__(self, data_dir: str = 'ecommerce_data'):
        """
        Initialize the data loader with the data directory path.

        Args:
            data_dir (str): Path to the directory containing CSV files
        """
        self.data_dir = data_dir
        self.orders = None
        self.order_items = None
        self.products = None
        self.customers = None
        self.reviews = None

    def load_all_datasets(self) -> Dict[str, pd.DataFrame]:
        """
        Load all e-commerce datasets from CSV files.

        Returns:
            Dict[str, pd.DataFrame]: Dictionary containing all loaded datasets
        """
        self.orders = pd.read_csv(f'{self.data_dir}/orders_dataset.csv')
        self.order_items = pd.read_csv(f'{self.data_dir}/order_items_dataset.csv')
        self.products = pd.read_csv(f'{self.data_dir}/products_dataset.csv')
        self.customers = pd.read_csv(f'{self.data_dir}/customers_dataset.csv')
        self.reviews = pd.read_csv(f'{self.data_dir}/order_reviews_dataset.csv')

        return {
            'orders': self.orders,
            'order_items': self.order_items,
            'products': self.products,
            'customers': self.customers,
            'reviews': self.reviews
        }

    def prepare_orders_data(self) -> pd.DataFrame:
        """
        Prepare orders data with proper datetime conversions and derived columns.

        Returns:
            pd.DataFrame: Processed orders dataframe with datetime columns
        """
        if self.orders is None:
            raise ValueError("Orders data not loaded. Call load_all_datasets() first.")

        orders_prep = self.orders.copy()

        # Convert timestamp columns to datetime
        datetime_columns = [
            'order_purchase_timestamp',
            'order_approved_at',
            'order_delivered_carrier_date',
            'order_delivered_customer_date',
            'order_estimated_delivery_date'
        ]

        for col in datetime_columns:
            orders_prep[col] = pd.to_datetime(orders_prep[col])

        # Extract year and month from purchase timestamp
        orders_prep['year'] = orders_prep['order_purchase_timestamp'].dt.year
        orders_prep['month'] = orders_prep['order_purchase_timestamp'].dt.month

        return orders_prep

    def create_sales_dataset(
        self,
        orders_prep: pd.DataFrame,
        status_filter: str = 'delivered'
    ) -> pd.DataFrame:
        """
        Create consolidated sales dataset by merging orders and order items.

        Args:
            orders_prep (pd.DataFrame): Prepared orders dataframe
            status_filter (str): Order status to filter by (default: 'delivered')

        Returns:
            pd.DataFrame: Consolidated sales dataframe
        """
        if self.order_items is None:
            raise ValueError("Order items data not loaded. Call load_all_datasets() first.")

        # Merge order items with orders
        sales_data = pd.merge(
            left=self.order_items[['order_id', 'order_item_id', 'product_id', 'price', 'freight_value']],
            right=orders_prep[[
                'order_id', 'order_status', 'order_purchase_timestamp',
                'order_delivered_customer_date', 'year', 'month'
            ]],
            on='order_id',
            how='inner'
        )

        # Filter by order status
        if status_filter:
            sales_data = sales_data[sales_data['order_status'] == status_filter].copy()

        return sales_data

    def add_product_categories(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Add product category information to sales data.

        Args:
            sales_data (pd.DataFrame): Sales dataframe

        Returns:
            pd.DataFrame: Sales dataframe with product categories
        """
        if self.products is None:
            raise ValueError("Products data not loaded. Call load_all_datasets() first.")

        sales_with_categories = pd.merge(
            left=sales_data,
            right=self.products[['product_id', 'product_category_name']],
            on='product_id',
            how='left'
        )

        return sales_with_categories

    def add_customer_info(
        self,
        sales_data: pd.DataFrame,
        orders_prep: pd.DataFrame
    ) -> pd.DataFrame:
        """
        Add customer geographic information to sales data.

        Args:
            sales_data (pd.DataFrame): Sales dataframe
            orders_prep (pd.DataFrame): Prepared orders dataframe

        Returns:
            pd.DataFrame: Sales dataframe with customer information
        """
        if self.customers is None:
            raise ValueError("Customers data not loaded. Call load_all_datasets() first.")

        # First merge with orders to get customer_id
        sales_with_customer_id = pd.merge(
            left=sales_data,
            right=orders_prep[['order_id', 'customer_id']],
            on='order_id',
            how='left'
        )

        # Then merge with customers to get geographic info
        sales_with_customer = pd.merge(
            left=sales_with_customer_id,
            right=self.customers[['customer_id', 'customer_state', 'customer_city']],
            on='customer_id',
            how='left'
        )

        return sales_with_customer

    def add_review_scores(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Add review scores to sales data.

        Args:
            sales_data (pd.DataFrame): Sales dataframe

        Returns:
            pd.DataFrame: Sales dataframe with review scores
        """
        if self.reviews is None:
            raise ValueError("Reviews data not loaded. Call load_all_datasets() first.")

        sales_with_reviews = pd.merge(
            left=sales_data,
            right=self.reviews[['order_id', 'review_score']],
            on='order_id',
            how='left'
        )

        return sales_with_reviews

    def filter_by_date_range(
        self,
        sales_data: pd.DataFrame,
        year: Optional[int] = None,
        month: Optional[int] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None
    ) -> pd.DataFrame:
        """
        Filter sales data by year, month, or custom date range.

        Args:
            sales_data (pd.DataFrame): Sales dataframe
            year (int, optional): Year to filter by
            month (int, optional): Month to filter by (requires year)
            start_date (str, optional): Start date in 'YYYY-MM-DD' format
            end_date (str, optional): End date in 'YYYY-MM-DD' format

        Returns:
            pd.DataFrame: Filtered sales dataframe
        """
        filtered_data = sales_data.copy()

        # Filter by year and/or month
        if year is not None:
            filtered_data = filtered_data[filtered_data['year'] == year]

            if month is not None:
                filtered_data = filtered_data[filtered_data['month'] == month]

        # Filter by custom date range
        if start_date is not None:
            start_dt = pd.to_datetime(start_date)
            filtered_data = filtered_data[
                filtered_data['order_purchase_timestamp'] >= start_dt
            ]

        if end_date is not None:
            end_dt = pd.to_datetime(end_date)
            filtered_data = filtered_data[
                filtered_data['order_purchase_timestamp'] <= end_dt
            ]

        return filtered_data

    def calculate_delivery_time(self, sales_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate delivery time in days for each order.

        Args:
            sales_data (pd.DataFrame): Sales dataframe with delivery dates

        Returns:
            pd.DataFrame: Sales dataframe with delivery_days column
        """
        sales_with_delivery = sales_data.copy()

        sales_with_delivery['delivery_days'] = (
            sales_with_delivery['order_delivered_customer_date'] -
            sales_with_delivery['order_purchase_timestamp']
        ).dt.days

        return sales_with_delivery

    def categorize_delivery_speed(self, days: float) -> str:
        """
        Categorize delivery time into speed categories.

        Args:
            days (float): Number of days for delivery

        Returns:
            str: Delivery speed category
        """
        if pd.isna(days):
            return 'Unknown'
        elif days <= 3:
            return '1-3 days'
        elif days <= 7:
            return '4-7 days'
        else:
            return '8+ days'
