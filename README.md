# HR Attrition Risk Management System

A complete machine learning solution to predict employee attrition, identify high-risk employees, and provide actionable retention strategies. Built for TechCorp Solutions to reduce ₹3.55 Crore annual turnover costs.

## Business Problem

**Company:** TechCorp Solutions (Mid-sized tech company)  
**Challenge:** 16.1% employee attrition rate (237 employees)  
**Annual Cost:** ₹3.55 Crore (237 employees × ₹15 lakh replacement cost)  
**Goal:** Reduce attrition to 10% and save ₹1.8 Crore annually

## Solution Overview

Built an end-to-end ML system that:
- **Predicts** which employees will leave with 82% accuracy
- **Identifies** 102 high-risk employees (70% catch rate)
- **Recommends** specific retention strategies per risk category
- **Saves** ₹4.95 Lakh by catching 33 potential leavers early

## Key Findings

### Critical Attrition Drivers

1. **Salary (Top Factor - 8.45% importance)**
   - Employees who left earn ₹20.4 Lakh LESS annually
   - Low salary (<₹2.5L/month): 28.6% attrition
   - High salary (>₹8.3L/month): Only 8.9% attrition

2. **Overtime (3X Impact - 5.78% importance)**
   - With overtime: 30.5% attrition
   - Without overtime: 10.4% attrition

3. **Department - Sales Critical**
   - Sales: 20.6% attrition (highest)
   - R&D: 13.8% attrition (best)

4. **Work-Life Balance**
   - Poor balance: 31.3% attrition
   - Good balance: 14-17% attrition

5. **Entry-Level Employees**
   - Level 1: 26.3% attrition
   - Senior levels: <8% attrition

### High-Risk Group Identified
- **49 employees** with: Low salary + Overtime + <2 years tenure
- **67.3% of them will leave** (critical intervention needed)

## Technical Solution

### Machine Learning Model
- **Algorithm:** Random Forest Classifier
- **Accuracy:** 82.31%
- **Recall:** 70.2% (catches 33 out of 47 leavers)
- **Risk Scoring:** High (>50%), Medium (30-50%), Low (<30%)

### Risk Categories Performance
| Risk Level | Employees | Actual Attrition Rate |
|------------|-----------|----------------------|
| High Risk  | 31        | 41.9%               |
| Medium Risk| 71        | 28.2%               |
| Low Risk   | 192       | 7.3%                |

## Project Structure
```
hr-attrition-analysis/
├── data/
│   ├── raw/                    # Original HR dataset
│   └── processed/              # Cleaned data
├── notebooks/
│   ├── 01_business_problem_and_data_exploration.ipynb
│   └── 02_machine_learning_model.ipynb
├── sql/
│   └── attrition_queries.sql   # SQL queries for HR team
├── dashboards/
│   └── attrition_dashboard.py  # Interactive Streamlit dashboard
├── reports/
│   ├── department_salary_attrition.png
│   ├── overtime_satisfaction_attrition.png
│   └── feature_importance.png
└── README.md
```

## Tools & Technologies

- **Python 3.11:** Data processing and ML
- **Pandas & NumPy:** Data manipulation
- **Scikit-learn:** Machine learning (Random Forest)
- **Matplotlib & Seaborn:** Static visualizations
- **Plotly:** Interactive charts
- **Streamlit:** Web dashboard
- **SQL:** Database queries
- **Jupyter Notebook:** Analysis documentation

## Key Deliverables

### 1. Predictive Model
- Trained Random Forest model ready for deployment
- Risk scoring system for all employees
- Feature importance analysis

### 2. Interactive Dashboard

![Dashboard Screenshot](reports/dashboard_screenshot.png)

Run the dashboard locally:
```bash
cd dashboards
streamlit run attrition_dashboard.py
```

**Dashboard Features:**
- 📊 Real-time filtering by department and age
- 💰 Key metrics in Indian Rupees (₹ Lakhs and Crores)
- 📈 Interactive visualizations:
  - Attrition by Department
  - Salary Distribution by Attrition
  - Overtime Impact Analysis
  - Job Satisfaction Trends
- 🚨 High-risk employee identification table
- 💡 Actionable recommendations for HR team

**Live Demo:** The dashboard provides real-time insights for managers to:
- Identify at-risk employees immediately
- Filter by department to see team-specific risks
- Track key metrics: ₹2.75 Cr annual cost, 16.1% attrition rate
- Export high-risk employee lists for intervention
### 3. SQL Queries
10 production-ready queries in `sql/attrition_queries.sql`:
- Overall attrition statistics
- Department-wise analysis
- High-risk employee identification
- Salary comparison analysis
- Overtime impact metrics

### 4. Business Recommendations

**Priority 1 - Salary Adjustments (High Impact)**
- Review compensation for employees earning <₹2.5L/month
- Market rate benchmarking
- Performance-based raises for high-risk critical employees
- **Expected Impact:** Save ₹50 Lakh annually

**Priority 2 - Reduce Overtime (Critical)**
- Hire 10-15 additional staff
- Implement better workload distribution
- Flexible scheduling options
- **Expected Impact:** Reduce attrition by 10%, save ₹62 Lakh

**Priority 3 - Sales Department Focus**
- Sales-specific retention bonuses
- Career growth pathways
- Stress management programs
- **Expected Impact:** Save 30 Sales employees = ₹45 Lakh

**Priority 4 - Entry-Level Employee Support**
- Structured onboarding program
- Mentorship assignments
- 90-day check-ins
- **Expected Impact:** Reduce new hire attrition by 15%

**Priority 5 - Work-Life Balance Initiatives**
- Flexible work arrangements
- Mental health support
- Mandatory time-off policies
- **Expected Impact:** Improve retention by 8%

## Business Impact & ROI

### Current State
- 237 employees leave annually
- Cost: ₹3.55 Crore per year

### With ML System Implementation
- Identify 102 high-risk employees
- Catch 70% of potential leavers (33 employees)
- Immediate savings: ₹49.5 Lakh

### With Full Recommendations (12 months)
- Reduce attrition from 16.1% to 10%
- Save 90 employees from leaving
- **Total Annual Savings: ₹1.35 Crore**
- **ROI:** 10:1 (Implementation cost << savings)

## Dataset Information

**Source:** IBM HR Analytics Employee Attrition Dataset  
**Size:** 1,470 employees  
**Features:** 35 attributes  
**Period:** Historical employee data  
**Target:** Attrition (Yes/No)

## How to Run This Project

### 1. Clone and Setup
```bash
git clone https://github.com/priyanka7411/hr-attrition-analysis.git
cd hr-attrition-analysis
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run Analysis Notebooks
```bash
jupyter notebook
# Open notebooks in order: 01, then 02
```

### 3. Launch Dashboard
```bash
cd dashboards
streamlit run attrition_dashboard.py
```

### 4. Execute SQL Queries
Load `sql/attrition_queries.sql` into your SQL database

## Future Enhancements

1. **Real-time Monitoring:** Integrate with HRIS for live predictions
2. **Automated Alerts:** Email notifications for high-risk employees
3. **A/B Testing:** Measure retention program effectiveness
4. **Exit Interview Analysis:** NLP on exit interview text
5. **Predictive Timeline:** Estimate when an employee will leave

## Author

**Priyanka Malavade**  
BCA Graduate | GUVI Certified Data Scientist (2025)

- **Email:** priyasmalavade@gmail.com
- **LinkedIn:** [linkedin.com/in/priyanka-malavade-b34677298](https://www.linkedin.com/in/priyanka-malavade-b34677298/)
- **GitHub:** [github.com/priyanka7411](https://github.com/priyanka7411)

## License

This project is for educational and portfolio purposes.

---

**Note:** All financial figures use Indian Rupee (₹) with exchange rate: 1 USD = ₹83  
**Replacement Cost:** ₹12.5 Lakhs per employee (industry standard for tech roles)