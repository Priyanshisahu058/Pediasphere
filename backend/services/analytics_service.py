import io
import base64
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, Any

from .firebase_service import firebase_service_instance

class AnalyticsService:
    def __init__(self):
        # Set modern aesthetic styling
        sns.set_theme(style="whitegrid")

    def _fig_to_base64(self, fig) -> str:
        """Helper to convert Matplotlib figure to base64 PNG string."""
        buf = io.BytesIO()
        fig.savefig(buf, format='png', bbox_inches='tight', dpi=120)
        plt.close(fig)
        buf.seek(0)
        return base64.b64encode(buf.read()).decode('utf-8')

    def generate_weight_trend_chart(self, user_id: str) -> str:
        """
        Processes weight history with pandas and renders a Matplotlib line chart.
        """
        records = firebase_service_instance.get_user_child_records(user_id)
        weight_data = records.get("weightHistory", [])

        df = pd.DataFrame(weight_data)
        if df.empty:
            df = pd.DataFrame([
                {"date": "2024-01-01", "weight_kg": 5.0},
                {"date": "2024-06-01", "weight_kg": 8.5},
                {"date": "2024-12-01", "weight_kg": 11.0}
            ])

        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')

        fig, ax = plt.subplots(figsize=(7, 4.5))
        ax.plot(df['date'], df['weight_kg'], marker='o', color='#4F46E5', linewidth=2.5, markersize=7)
        ax.fill_between(df['date'], df['weight_kg'], alpha=0.15, color='#6366F1')

        ax.set_title("Child Growth Track - Weight Trend Over Time", fontsize=13, fontweight='bold', pad=12)
        ax.set_xlabel("Date", fontsize=10, labelpad=8)
        ax.set_ylabel("Weight (kg)", fontsize=10, labelpad=8)
        fig.autofmt_xdate()

        return self._fig_to_base64(fig)

    def generate_nutrient_breakdown_chart(self, user_id: str) -> str:
        """
        Processes diet logs with pandas and renders a Seaborn bar chart.
        """
        records = firebase_service_instance.get_user_child_records(user_id)
        nutrition_data = records.get("nutritionLogs", [])

        df = pd.DataFrame(nutrition_data)
        if df.empty:
            df = pd.DataFrame([
                {"meal": "Breakfast", "calories": 250, "protein_g": 8},
                {"meal": "Lunch", "calories": 350, "protein_g": 12},
                {"meal": "Snacks", "calories": 150, "protein_g": 4},
                {"meal": "Dinner", "calories": 300, "protein_g": 10}
            ])

        # Aggregate daily average by meal using pandas
        summary_df = df.groupby("meal", as_index=False)[["calories", "protein_g"]].mean()

        fig, ax1 = plt.subplots(figsize=(7.5, 4.5))

        # Seaborn barplot for Calories
        sns.barplot(data=summary_df, x="meal", y="calories", ax=ax1, palette="Blues_d", alpha=0.85)
        ax1.set_ylabel("Average Calories (kcal)", color="#1E40AF", fontweight='bold')
        ax1.set_title("Nutrient Breakdown by Meal Type", fontsize=13, fontweight='bold', pad=12)

        # Secondary axis for Protein
        ax2 = ax1.twinx()
        sns.lineplot(data=summary_df, x="meal", y="protein_g", ax=ax2, color="#DC2626", marker="s", linewidth=2.5, markersize=8)
        ax2.set_ylabel("Protein (g)", color="#DC2626", fontweight='bold')
        ax2.grid(False)

        return self._fig_to_base64(fig)

    def generate_vaccination_timeline_chart(self, user_id: str) -> str:
        """
        Processes vaccination records with pandas and renders a timeline.
        """
        records = firebase_service_instance.get_user_child_records(user_id)
        vac_data = records.get("vaccinationHistory", [])

        df = pd.DataFrame(vac_data)
        if df.empty:
            df = pd.DataFrame([
                {"name": "BCG", "status": "Completed"},
                {"name": "DPT (1st)", "status": "Completed"},
                {"name": "MMR (1st)", "status": "Pending"},
                {"name": "Typhoid", "status": "Upcoming"}
            ])

        fig, ax = plt.subplots(figsize=(8, 4.5))
        palette = {"Completed": "#10B981", "Pending": "#F59E0B", "Upcoming": "#3B82F6"}

        # Seaborn count / timeline representation
        sns.scatterplot(
            data=df, 
            x=range(len(df)), 
            y=[1]*len(df), 
            hue="status", 
            palette=palette, 
            s=250, 
            ax=ax,
            style="status",
            markers={"Completed": "o", "Pending": "X", "Upcoming": "D"}
        )

        for i, row in df.iterrows():
            ax.text(i, 1.03, row["name"], rotation=30, ha='left', va='bottom', fontsize=9, fontweight='semibold')

        ax.set_ylim(0.8, 1.3)
        ax.axis('off')
        ax.set_title("Vaccination Timeline & Status Tracker", fontsize=13, fontweight='bold', pad=25)
        ax.legend(loc='lower right', title="Status")

        return self._fig_to_base64(fig)

analytics_service_instance = AnalyticsService()
