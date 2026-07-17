import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px


API_URL = "http://localhost:8000"


def analytics_months_tab():
    response = requests.get(f"{API_URL}/monthly_summary/")
    monthly_summary = response.json()

    df = pd.DataFrame(monthly_summary)
    df.rename(columns={
        "expense_month": "Month Number",
        "total": "Total Spending"
    }, inplace=True)
    df["Month"] = pd.to_datetime(
    dict(
        year=df["expense_year"],
        month=df["Month Number"],
        day=1
    )).dt.strftime("%b %Y")

    # ADD YEAR FILTER HERE
    years = sorted(df["expense_year"].unique())
    selected_year = st.selectbox("Year", ["All"] + [str(y) for y in years])
    if selected_year != "All":
        df = df[df["expense_year"] == int(selected_year)]


    df_sorted = df.sort_values(by="Month Number")
    df_sorted["MoM Growth %"] = (df_sorted["Total Spending"].pct_change() * 100).round(2)

    # KPI Calculations
    total_spend = df["Total Spending"].sum()
    avg_monthly_spend = round(df["Total Spending"].mean(), 2)
    top_month = df.loc[df["Total Spending"].idxmax(), "Month"]
    top_month_spend = df["Total Spending"].max()

    # KPI Display
    kpi1, kpi2, kpi3 = st.columns(3)
    with kpi1:
        st.metric(label="💰 Total Spend", value=f"₹{total_spend:,.0f}")
    with kpi2:
        st.metric(label="📈 Avg Monthly Spend", value=f"₹{avg_monthly_spend:,.0f}")
    with kpi3:
        st.metric(label="🏆 Top Month", value=top_month)
    
    
    st.subheader("Monthly Spending Trend")
    #st.line_chart(data=df_sorted.set_index("Month")["Total Spending"],use_container_width=True)
    # st.bar_chart(data=df_sorted.set_index("Month")['Total Spending'], use_container_width=True)
    fig = px.bar(df_sorted,x="Month",y="Total Spending",text="Total Spending")
    fig.update_traces(texttemplate='₹%{y:,.0f}',textposition='outside')
    #fig.update_layout(xaxis_title="Month",yaxis_title="Amount (₹)",height=500)
    fig.update_layout(margin=dict(t=10, b=20, l=20, r=20))
    st.plotly_chart(fig, use_container_width=True)

    
    display_df = df_sorted[["Month", "Total Spending", "MoM Growth %"]].copy()
    display_df["Total Spending"] = display_df["Total Spending"].map("₹{:,.2f}".format)
    #display_df["MoM Growth %"] = display_df[ "MoM Growth %"].apply(lambda x: "-" if pd.isna(x) else f"{x:.2f}%")
    def format_growth(x):
        if pd.isna(x):
            return "-"
        elif x < 0:
            return f"🟢 {x:.2f}%"
        else:
            return f"🔴 +{x:.2f}%"

    display_df["MoM Growth %"] = display_df["MoM Growth %"].apply(format_growth)
    st.dataframe(display_df,use_container_width=True,hide_index=True)


    st.info(f"Highest spending occurred in {top_month} with ₹{top_month_spend:,.0f}")
    lowest_month = df.loc[df["Total Spending"].idxmin(), "Month"]
    lowest_spend = df["Total Spending"].min()
    st.info(f"Lowest spending occurred in {lowest_month} with ₹{lowest_spend:,.0f}")