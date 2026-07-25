import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


class ChartGenerator:
    """
    Generates interactive Plotly charts for the AML dashboard.
    Every function returns a Plotly Figure object.
    """

    # -------------------------------------------------------
    # Transaction Amount Distribution
    # -------------------------------------------------------
    @staticmethod
    def create_amount_histogram(df: pd.DataFrame):

        if "amount" not in df.columns:
            return go.Figure()

        fig = px.histogram(
            df,
            x="amount",
            nbins=40,
            title="Transaction Amount Distribution",
            labels={"amount": "Transaction Amount"},
        )

        fig.update_layout(
            template="plotly_white",
            xaxis_title="Amount",
            yaxis_title="Frequency"
        )

        return fig

    # -------------------------------------------------------
    # Country Distribution
    # -------------------------------------------------------
    @staticmethod
    def create_country_bar_chart(df: pd.DataFrame):

        if "country" not in df.columns:
            return go.Figure()

        country_df = (
            df["country"]
            .value_counts()
            .reset_index()
        )

        country_df.columns = ["Country", "Transactions"]

        fig = px.bar(
            country_df,
            x="Country",
            y="Transactions",
            title="Transactions by Country"
        )

        fig.update_layout(
            template="plotly_white",
            xaxis_title="Country",
            yaxis_title="Transactions"
        )

        return fig

    # -------------------------------------------------------
    # Transaction Type Distribution
    # -------------------------------------------------------
    @staticmethod
    def create_transaction_type_pie(df: pd.DataFrame):

        if "transaction_type" not in df.columns:
            return go.Figure()

        tx_df = (
            df["transaction_type"]
            .value_counts()
            .reset_index()
        )

        tx_df.columns = ["Transaction Type", "Count"]

        fig = px.pie(
            tx_df,
            names="Transaction Type",
            values="Count",
            title="Transaction Type Distribution"
        )

        fig.update_traces(textposition="inside", textinfo="percent+label")

        return fig

    # -------------------------------------------------------
    # Daily Transaction Trend
    # -------------------------------------------------------
    @staticmethod
    def create_daily_transaction_chart(df: pd.DataFrame):

        if "timestamp" not in df.columns:
            return go.Figure()

        temp = df.copy()

        temp["Date"] = pd.to_datetime(
            temp["timestamp"]
        ).dt.date

        trend = (
            temp.groupby("Date")
            .size()
            .reset_index(name="Transactions")
        )

        fig = px.line(
            trend,
            x="Date",
            y="Transactions",
            title="Daily Transaction Trend",
            markers=True
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    # -------------------------------------------------------
    # Hourly Transaction Trend
    # -------------------------------------------------------
    @staticmethod
    def create_hourly_transaction_chart(df: pd.DataFrame):

        if "timestamp" not in df.columns:
            return go.Figure()

        temp = df.copy()

        temp["Hour"] = pd.to_datetime(
            temp["timestamp"]
        ).dt.hour

        hourly = (
            temp.groupby("Hour")
            .size()
            .reset_index(name="Transactions")
        )

        fig = px.line(
            hourly,
            x="Hour",
            y="Transactions",
            markers=True,
            title="Hourly Transaction Trend"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    # -------------------------------------------------------
    # Correlation Heatmap
    # -------------------------------------------------------
    @staticmethod
    def create_correlation_heatmap(df: pd.DataFrame):

        numeric_df = df.select_dtypes(include="number")

        if numeric_df.empty:
            return go.Figure()

        corr = numeric_df.corr()

        fig = px.imshow(
            corr,
            text_auto=True,
            title="Correlation Heatmap",
            aspect="auto"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    # -------------------------------------------------------
    # Amount Box Plot
    # -------------------------------------------------------
    @staticmethod
    def create_box_plot(df: pd.DataFrame):

        if "amount" not in df.columns:
            return go.Figure()

        fig = px.box(
            df,
            y="amount",
            title="Transaction Amount Box Plot"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    # -------------------------------------------------------
    # Top Customers
    # -------------------------------------------------------
    @staticmethod
    def create_top_customers_chart(df: pd.DataFrame, top_n=10):

        if "customer_id" not in df.columns:
            return go.Figure()

        customers = (
            df["customer_id"]
            .value_counts()
            .head(top_n)
            .reset_index()
        )

        customers.columns = ["Customer", "Transactions"]

        fig = px.bar(
            customers,
            x="Customer",
            y="Transactions",
            title=f"Top {top_n} Customers by Transactions"
        )

        fig.update_layout(
            template="plotly_white"
        )

        return fig

    # -------------------------------------------------------
    # Country vs Amount
    # -------------------------------------------------------
    @staticmethod
    def create_country_amount_chart(df: pd.DataFrame):

        if (
            "country" not in df.columns or
            "amount" not in df.columns
        ):
            return go.Figure()

        country = (
            df.groupby("country")["amount"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            country,
            x="country",
            y="amount",
            title="Total Transaction Amount by Country"
        )

        fig.update_layout(
            template="plotly_white"
        )
        return fig