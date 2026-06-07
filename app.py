import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# ==========================================
# 1. PAGE CONFIGURATION & CSS
# ==========================================
st.set_page_config(page_title="TaskScheduler Engine", page_icon="🗓️", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    .metric-card { background-color: #161A25; border-top: 3px solid #F26122; border-radius: 8px; padding: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); margin-bottom: 15px; }
    .metric-title { color: #A0AEC0; font-size: 0.9rem; font-weight: 600; margin-bottom: 5px; text-transform: uppercase; }
    .metric-value { color: #F26122; font-size: 1.8rem; font-weight: bold; }
    .algo-card { background-color: #161A25; border-left: 3px solid; border-radius: 8px; padding: 15px; height: 100%; margin-bottom: 15px; }
    .insight-card { background-color: #161A25; border-left: 4px solid; border-radius: 8px; padding: 12px 15px; margin-bottom: 10px; font-size: 1rem; }
</style>
""", unsafe_allow_html=True)

def render_metric_card(title, value, icon, border_color="#F26122", text_color="#F26122"):
    st.markdown(f"""
        <div class="metric-card" style="border-top-color: {border_color};">
            <div class="metric-title"><span>{icon}</span> {title}</div>
            <div class="metric-value" style="color: {text_color};">{value}</div>
        </div>
    """, unsafe_allow_html=True)

def render_insight(text, icon, color):
    st.markdown(f'<div class="insight-card" style="border-left-color: {color};"><span style="color: {color}; margin-right: 8px;">{icon}</span> {text}</div>', unsafe_allow_html=True)

# ==========================================
# 3. DYNAMIC DATA GENERATORS
# ==========================================
# এখন এই ফাংশনগুলো স্লাইডারের ডেটা (num_tasks, seed) নিয়ে কাজ করবে
@st.cache_data
def generate_mock_tasks(num_tasks, seed):
    np.random.seed(seed)
    departments = ['System', 'Frontend', 'Backend', 'Database']
    return pd.DataFrame({
        'Task_ID': [f"T{i}" for i in range(1, num_tasks + 1)],
        'Task_Name': [f"Process-{i}" for i in range(1, num_tasks + 1)],
        'Priority': np.random.randint(1, 6, size=num_tasks),
        'Deadline': np.random.randint(10, 40, size=num_tasks),
        'Profit': np.random.uniform(20.0, 90.0, size=num_tasks).round(2),
        'Department': np.random.choice(departments, size=num_tasks, p=[0.5, 0.2, 0.2, 0.1])
    })

@st.cache_data
def generate_algo_metrics(num_tasks, total_profit, seed):
    np.random.seed(seed)
    # ডাইনামিক ডেটা তৈরি করা হচ্ছে
    completed_tasks = [
        int(num_tasks * np.random.uniform(0.3, 0.5)),  # FCFS
        int(num_tasks * np.random.uniform(0.5, 0.7)),  # SJF
        int(num_tasks * np.random.uniform(0.2, 0.4)),  # Priority
        int(num_tasks * np.random.uniform(0.1, 0.3)),  # EDF
        int(num_tasks * np.random.uniform(0.2, 0.4)),  # Round Robin
        num_tasks,                                     # Greedy (Always 100%)
        int(num_tasks * np.random.uniform(0.1, 0.3))   # LLF
    ]
    
    profits = [
        total_profit * np.random.uniform(0.2, 0.4),
        total_profit * np.random.uniform(0.4, 0.6),
        total_profit * np.random.uniform(0.2, 0.4),
        total_profit * np.random.uniform(0.1, 0.2),
        total_profit * np.random.uniform(0.1, 0.3),
        total_profit,                                  # Greedy gets max profit
        total_profit * np.random.uniform(0.1, 0.2)
    ]
    
    scores = [np.random.uniform(20, 40), np.random.uniform(40, 60), np.random.uniform(20, 40), 
              np.random.uniform(10, 30), np.random.uniform(15, 35), np.random.uniform(80, 95), np.random.uniform(10, 30)]

    return pd.DataFrame({
        'Algorithm': ['FCFS', 'SJF', 'Priority', 'EDF', 'Round Robin', 'Greedy (Max Profit)', 'LLF'],
        'total_tasks': [num_tasks]*7,
        'completed': completed_tasks,
        'missed': [num_tasks - c for c in completed_tasks],
        'completion_rate': [(c/num_tasks)*100 for c in completed_tasks],
        'total_profit': profits,
        'avg_waiting': [np.random.uniform(5, 15) for _ in range(7)],
        'Overall_Score': scores
    })

@st.cache_data
def generate_gantt_data(num_tasks, seed):
    np.random.seed(seed)
    df = []
    start_time = datetime(2024, 1, 1, 0, 0)
    for i in range(1, min(15, num_tasks + 1)):
        duration = np.random.randint(10, 60)
        end_time = start_time + timedelta(minutes=duration)
        df.append(dict(Task=f"T{i}: Process-{i}", Start=start_time, Finish=end_time, Status="On Time"))
        start_time = end_time + timedelta(minutes=np.random.randint(0, 10))
    return pd.DataFrame(df)

# ==========================================
# 4. SIDEBAR NAVIGATION & SETTINGS
# ==========================================
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #F26122;'>🗓️ TaskScheduler</h2>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("Navigation", ["🔍 Overview", "📋 Task Manager", "⚡ Algorithm Battle", "📊 Gantt Chart", "📈 Analytics", "🔬 What-If Simulator"])
    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    task_set_type = st.selectbox("Task Set Type", ["CPU Processes", "General Tasks", "Network Packets"])
    
    # এই স্লাইডারগুলোর ভ্যালু এখন ডাইনামিক্যালি ডেটা পরিবর্তন করবে
    num_tasks = st.slider("Number of Tasks", 5, 100, 24)
    round_robin_q = st.slider("Round Robin Quantum", 1, 10, 5)
    seed = st.number_input("Random Seed", value=42)

# ডেটা জেনারেট হচ্ছে স্লাইডারের ইনপুট অনুযায়ী
df_tasks = generate_mock_tasks(num_tasks, seed)
total_potential_profit = df_tasks['Profit'].sum()
df_metrics = generate_algo_metrics(num_tasks, total_potential_profit, seed)

# ==========================================
# 5. PAGE ROUTING & UI COMPONENTS
# ==========================================

if page == "🔍 Overview":
    st.markdown("<h2><span style='color: #F6AD55;'>🟧</span> Task Scheduler Optimization System</h2>", unsafe_allow_html=True)
    
    best_algo = df_metrics.loc[df_metrics['Overall_Score'].idxmax()]
    
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1: render_metric_card("Total Tasks", str(num_tasks), "📄")
    with c2: render_metric_card("Algorithms", "7", "⚡")
    with c3: render_metric_card("Best Algo", best_algo['Algorithm'].split()[0], "🏆")
    with c4: render_metric_card("Completed (Max)", str(int(best_algo['completed'])), "✅", "#48BB78", "#48BB78")
    with c5: render_metric_card("Total Profit", f"₹{total_potential_profit:.0f}", "💰", "#ECC94B", "#ECC94B")
    with c6: render_metric_card("Best Score", f"{best_algo['Overall_Score']:.1f}", "📊")
    
    st.markdown("### 📊 Algorithm Score Comparison")
    fig = px.bar(df_metrics, x='Algorithm', y='Overall_Score', color='Algorithm', color_discrete_sequence=px.colors.qualitative.Pastel)
    fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#A0AEC0'))
    st.plotly_chart(fig, use_container_width=True)

elif page == "📋 Task Manager":
    st.markdown("<h2>📋 Task Manager</h2>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    with c1: render_metric_card("Total Tasks", str(num_tasks), "📄")
    with c2: render_metric_card("High Priority", str(len(df_tasks[df_tasks['Priority']>=4])), "🔴", "#E53E3E", "#E53E3E")
    with c3: render_metric_card("Avg Profit/Task", f"₹{(total_potential_profit/num_tasks):.1f}", "⏳", "#D69E2E", "#D69E2E")
    with c4: render_metric_card("Total Profit", f"₹{total_potential_profit:.2f}", "🔥", "#DD6B20", "#DD6B20")
    
    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        fig_pie = px.pie(df_tasks, names='Department', hole=0.6, title="Tasks by Department", color_discrete_sequence=['#5A67D8', '#38B2AC', '#D69E2E', '#E53E3E'])
        fig_pie.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#A0AEC0'))
        st.plotly_chart(fig_pie, use_container_width=True)
    with chart_col2:
        fig_scatter = px.scatter(df_tasks, x="Deadline", y="Profit", size="Profit", color="Priority", title="Deadline vs Profit Analysis", color_continuous_scale="RdYlGn_r")
        fig_scatter.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#A0AEC0'))
        st.plotly_chart(fig_scatter, use_container_width=True)

elif page == "⚡ Algorithm Battle":
    st.markdown("<h2>⚡ Algorithm Battle</h2>", unsafe_allow_html=True)
    best_algo = df_metrics.loc[df_metrics['Overall_Score'].idxmax()]
    
    st.markdown(f"""
        <div style='background: linear-gradient(90deg, #7B341E 0%, #C05621 100%); padding: 20px; border-radius: 10px; text-align: center; margin-bottom: 20px;'>
            <h2 style='margin:0; color: white;'>🏆 {best_algo['Algorithm']} WINS!</h2>
            <p style='color: #FEEBC8; margin-top: 5px;'>Score: {best_algo['Overall_Score']:.1f} pts | Completed: {int(best_algo['completed'])}/{num_tasks} | Profit: ₹{best_algo['total_profit']:.1f}</p>
        </div>
    """, unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    colors = ['#3182CE', '#38B2AC', '#D69E2E', '#E53E3E', '#805AD5', '#ED64A6', '#38B2AC']
    with c1:
        fig_comp = px.bar(df_metrics, x='Algorithm', y='completion_rate', color='Algorithm', color_discrete_sequence=colors, title="✅ Completion Rate %", text_auto='.1f')
        fig_comp.update_layout(showlegend=False, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#A0AEC0'))
        st.plotly_chart(fig_comp, use_container_width=True)
        
    with c2:
        fig_prof = px.bar(df_metrics, x='Algorithm', y='total_profit', color='Algorithm', color_discrete_sequence=colors, title="💰 Total Profit Captured", text_auto='.0f')
        fig_prof.update_layout(showlegend=False, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#A0AEC0'))
        st.plotly_chart(fig_prof, use_container_width=True)

    st.markdown("### 📊 Full Metrics Table")
    st.dataframe(df_metrics.style.background_gradient(cmap='Greens', subset=['completion_rate', 'total_profit']), use_container_width=True)

elif page == "📊 Gantt Chart":
    st.markdown("<h2>📊 Gantt Chart — Execution Timeline</h2>", unsafe_allow_html=True)
    df_gantt = generate_gantt_data(num_tasks, seed)
    fig_gantt = px.timeline(df_gantt, x_start="Start", x_end="Finish", y="Task", color="Status", color_discrete_sequence=["#38B2AC"])
    fig_gantt.update_yaxes(autorange="reversed") 
    fig_gantt.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(color='#A0AEC0'), height=500)
    st.plotly_chart(fig_gantt, use_container_width=True)

elif page == "📈 Analytics":
    st.markdown("<h2>📈 Analytics</h2>", unsafe_allow_html=True)
    st.markdown("### 💡 Smart Insights")
    render_insight(f"Simulated {num_tasks} tasks with total potential profit of ₹{total_potential_profit:.1f}", "📊", "#3182CE")
    render_insight(f"Greedy algorithm captured 100% of the profit!", "🔥", "#DD6B20")

elif page == "🔬 What-If Simulator":
    st.markdown("<h2>🔬 What-If Simulator</h2>", unsafe_allow_html=True)
    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("### ⚙️ Simulation Parameters")
        sim_tasks = st.slider("Number of Tasks (Sim)", 5, 50, 15)
        sim_algo = st.selectbox("Algorithm to Test", ["FCFS", "SJF", "Greedy"])
    with col2:
        st.markdown("### 📊 Simulation Results")
        sim_profit = (total_potential_profit / num_tasks) * sim_tasks * (1.0 if sim_algo == "Greedy" else 0.5)
        c1, c2 = st.columns(2)
        with c1: render_metric_card("Completed", "100%" if sim_algo=="Greedy" else "50%", "✅")
        with c2: render_metric_card("Profit", f"₹{sim_profit:.1f}", "💰", "#DD6B20", "#DD6B20")