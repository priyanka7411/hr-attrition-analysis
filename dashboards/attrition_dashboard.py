# HR Attrition Risk Dashboard
# Interactive tool for managers to monitor employee attrition risk

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="HR Attrition Risk Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('../data/raw/HR-Employee-Attrition.csv')
    # Convert USD to INR (1 USD = 83 INR approximately)
    df['MonthlyIncome_INR'] = df['MonthlyIncome'] * 83
    return df

df = load_data()

# Title and description
st.title("🎯 HR Attrition Risk Management Dashboard")
st.markdown("**TechCorp Solutions** - Employee Retention Analytics")
st.markdown("---")

# Sidebar filters
st.sidebar.header("Filters")
departments = st.sidebar.multiselect(
    "Select Department(s)",
    options=df['Department'].unique(),
    default=df['Department'].unique()
)

age_range = st.sidebar.slider(
    "Age Range",
    min_value=int(df['Age'].min()),
    max_value=int(df['Age'].max()),
    value=(int(df['Age'].min()), int(df['Age'].max()))
)

# Filter data
filtered_df = df[
    (df['Department'].isin(departments)) &
    (df['Age'] >= age_range[0]) &
    (df['Age'] <= age_range[1])
]

# Key Metrics Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_employees = len(filtered_df)
    st.metric("Total Employees", f"{total_employees:,}")

with col2:
    attrition_count = (filtered_df['Attrition'] == 'Yes').sum()
    if total_employees > 0:
        attrition_rate = (attrition_count / total_employees) * 100
    else:
        attrition_rate = 0
    st.metric("Attrition Rate", f"{attrition_rate:.1f}%", 
              delta=f"-{100-attrition_rate:.1f}% retention")

with col3:
    # Cost in INR (₹12.5 lakh per replacement)
    annual_cost = attrition_count * 1250000
    st.metric("Annual Attrition Cost", f"₹{annual_cost/10000000:.2f} Cr")

with col4:
    avg_salary = filtered_df['MonthlyIncome_INR'].mean()
    st.metric("Avg Monthly Salary", f"₹{avg_salary/100000:.2f} L")

st.markdown("---")

# Two column layout
col_left, col_right = st.columns(2)

# Chart 1: Attrition by Department
with col_left:
    st.subheader("📊 Attrition by Department")
    dept_data = filtered_df.groupby(['Department', 'Attrition']).size().unstack(fill_value=0)
    
    if len(dept_data) > 0 and dept_data.sum().sum() > 0:
        dept_data_pct = dept_data.div(dept_data.sum(axis=1), axis=0) * 100
        
        fig1 = go.Figure()
        if 'No' in dept_data.columns:
            fig1.add_trace(go.Bar(
                name='Stayed',
                x=dept_data_pct.index,
                y=dept_data_pct['No'],
                marker_color='#06D6A0'
            ))
        if 'Yes' in dept_data.columns:
            fig1.add_trace(go.Bar(
                name='Left',
                x=dept_data_pct.index,
                y=dept_data_pct['Yes'],
                marker_color='#EF476F'
            ))
        fig1.update_layout(barmode='stack', height=350)
        st.plotly_chart(fig1, use_container_width=True)
    else:
        st.info("No data available for selected filters")

# Chart 2: Salary vs Attrition (in Lakhs)
with col_right:
    st.subheader("💰 Salary Distribution by Attrition (₹ Lakhs)")
    filtered_df['Salary_Lakhs'] = filtered_df['MonthlyIncome_INR'] / 100000
    fig2 = px.box(
        filtered_df,
        x='Attrition',
        y='Salary_Lakhs',
        color='Attrition',
        color_discrete_map={'Yes': '#EF476F', 'No': '#06D6A0'},
        labels={'Salary_Lakhs': 'Monthly Salary (₹ Lakhs)'}
    )
    fig2.update_layout(height=350, showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# Chart 3: Overtime Impact
col_left2, col_right2 = st.columns(2)

with col_left2:
    st.subheader("⏰ Overtime Impact on Attrition")
    overtime_data = filtered_df.groupby(['OverTime', 'Attrition']).size().unstack(fill_value=0)
    
    if len(overtime_data) > 0 and overtime_data.sum().sum() > 0:
        overtime_pct = overtime_data.div(overtime_data.sum(axis=1), axis=0) * 100
        
        fig3 = go.Figure()
        if 'No' in overtime_pct.columns:
            fig3.add_trace(go.Bar(
                name='Stayed',
                x=['No Overtime', 'Yes Overtime'],
                y=[overtime_pct.loc['No', 'No'] if 'No' in overtime_pct.index else 0,
                   overtime_pct.loc['Yes', 'No'] if 'Yes' in overtime_pct.index else 0],
                marker_color='#06D6A0'
            ))
        if 'Yes' in overtime_pct.columns:
            fig3.add_trace(go.Bar(
                name='Left',
                x=['No Overtime', 'Yes Overtime'],
                y=[overtime_pct.loc['No', 'Yes'] if 'No' in overtime_pct.index else 0,
                   overtime_pct.loc['Yes', 'Yes'] if 'Yes' in overtime_pct.index else 0],
                marker_color='#EF476F'
            ))
        fig3.update_layout(barmode='stack', height=350)
        st.plotly_chart(fig3, use_container_width=True)
    else:
        st.info("No data available for selected filters")

# Chart 4: Job Satisfaction
with col_right2:
    st.subheader("😊 Job Satisfaction Impact")
    satisfaction_data = filtered_df.groupby(['JobSatisfaction', 'Attrition']).size().unstack(fill_value=0)
    
    if len(satisfaction_data) > 0 and 'Yes' in satisfaction_data.columns:
        satisfaction_pct = satisfaction_data.div(satisfaction_data.sum(axis=1), axis=0) * 100
        
        fig4 = px.line(
            x=satisfaction_pct.index,
            y=satisfaction_pct['Yes'],
            markers=True,
            labels={'x': 'Job Satisfaction (1=Low, 4=High)', 'y': 'Attrition Rate (%)'}
        )
        fig4.update_traces(line_color='#EF476F', marker_size=10)
        fig4.update_layout(height=350)
        st.plotly_chart(fig4, use_container_width=True)
    else:
        st.info("No data available for selected filters")

st.markdown("---")

# High Risk Employees Table
st.subheader("🚨 High-Risk Employees (Immediate Action Required)")
st.markdown("Employees with: **Low Salary (<₹2.5L/month) + Overtime + Low Tenure (<2 years)**")

# Convert threshold to INR (3000 USD * 83 = 249,000 INR ≈ 2.5 Lakhs)
high_risk = filtered_df[
    (filtered_df['MonthlyIncome_INR'] < 250000) &
    (filtered_df['OverTime'] == 'Yes') &
    (filtered_df['YearsAtCompany'] <= 2) &
    (filtered_df['Attrition'] == 'No')
][['EmployeeNumber', 'Age', 'Department', 'JobRole', 'MonthlyIncome_INR', 
   'YearsAtCompany', 'JobSatisfaction', 'WorkLifeBalance']].copy()

if len(high_risk) > 0:
    high_risk['Salary (₹L/month)'] = (high_risk['MonthlyIncome_INR'] / 100000).round(2)
    high_risk = high_risk.drop('MonthlyIncome_INR', axis=1)
    
    st.dataframe(
        high_risk.sort_values('Salary (₹L/month)'),
        use_container_width=True,
        height=300
    )
    st.warning(f"⚠️ {len(high_risk)} employees at HIGH RISK - 67% probability of leaving")
else:
    st.success("✅ No high-risk employees in current filter")

# Action Recommendations
st.markdown("---")
st.subheader("💡 Recommended Actions")

col_action1, col_action2, col_action3 = st.columns(3)

with col_action1:
    st.info("""
    **Salary Adjustments**
    - Review compensation for employees earning <₹2.5L/month
    - Market rate analysis
    - Performance-based raises
    """)

with col_action2:
    st.info("""
    **Reduce Overtime**
    - Hire additional staff
    - Better workload distribution
    - Flexible scheduling
    """)

with col_action3:
    st.info("""
    **Engagement Programs**
    - Mentorship for new employees
    - Career development plans
    - Regular satisfaction surveys
    """)

# Footer
st.markdown("---")
st.markdown("**Data Source:** HR Employee Attrition Dataset | **Cost per Replacement:** ₹12.5 Lakhs | **Exchange Rate:** 1 USD = ₹83")