import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import matplotlib.pyplot as plt


API_URL = "http://localhost:8000"


def analytics_category_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)
        response = response.json()

        data = {
            "Category": list(response.keys()),
            "Total Spending": [response[category]["total"] for category in response],
            "Percentage": [response[category]["percentage"] for category in response]
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        # KPI Calculations
        total_spend = df["Total Spending"].sum()
        top_category = df.loc[df["Total Spending"].idxmax(), "Category"]
        top_category_amount = df["Total Spending"].max()
        top_share = df["Percentage"].max()

        # KPI Display
        kpi1, kpi2, kpi3 = st.columns(3)
        with kpi1:
            st.metric(label="💰 Total Spend", value=f"₹{total_spend:,.0f}")
        with kpi2:
            st.metric(label="🏆 Top Category", value=top_category)
        with kpi3:
            st.metric(label="📊 Top Category Share", value=f"{top_share:.2f}%")
        

        st.subheader("Expense Breakdown By Category")
        # st.bar_chart(data=df_sorted.set_index("Category")['Percentage'], use_container_width=True)
        
        fig, ax = plt.subplots(figsize=(5, 5))
        fig.patch.set_alpha(0)
        ax.set_facecolor("none")
        wedges, texts, autotexts = ax.pie(
            df_sorted["Total Spending"],
            autopct="%1.1f%%",
            pctdistance=0.75,
            textprops={"color": "white"}
        )
        for autotext in autotexts:
            autotext.set_color("white")
        legend = ax.legend(
            wedges,
            df_sorted["Category"],
            title="Categories",
            loc="center left",
            bbox_to_anchor=(1, 0.5)
        )
        plt.setp(legend.get_texts(), color="black")
        plt.setp(legend.get_title(), color="black")

        legend.get_frame().set_facecolor("white")
        legend.get_frame().set_edgecolor("lightgray")
        legend.get_frame().set_alpha(1)
        ax.axis("equal")
        st.pyplot(fig, transparent=True)


        display_df = df_sorted.copy()
        display_df["Total Spending"] = display_df["Total Spending"].map("₹{:,.2f}".format)
        display_df["Percentage"] = display_df["Percentage"].map("{:.2f}%".format)
        st.dataframe(display_df, hide_index=True, use_container_width=True)