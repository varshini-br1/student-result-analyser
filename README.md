# 📊 Student Result Analyser Dashboard

A Python-based data analysis and visualization project that processes student academic records, generates performance insights, and produces a comprehensive multi-chart dashboard.

## 🚀 Features
- Automated synthetic dataset generation (200 students, 5 subjects)
- Grade calculation (A+, A, B, C, D, F) and Pass/Fail classification
- Department-wise and subject-wise performance analysis
- Interactive multi-chart dashboard with 6 visualizations
- Exportable CSV reports for further analysis

## 📈 Dashboard Includes
| Chart | Insight |
|-------|---------|
| Grade Distribution Bar Chart | Overall grade spread |
| Department-wise Average | Which dept performs best |
| Pass/Fail Pie Chart | Overall pass rate |
| Subject-wise Average | Strongest/weakest subjects |
| Attendance vs Performance Scatter | Correlation analysis |
| Gender-wise Box Plot | Score distribution by gender |

## 🛠️ Tech Stack
- **Python 3.x**
- **Pandas** — Data manipulation & analysis
- **NumPy** — Numerical computations
- **Matplotlib** — Data visualization & dashboard

## 📂 Project Structure
```
student-result-analyser/
├── student_analyser.py     # Main analysis script
├── requirements.txt        # Dependencies
├── output/
│   ├── student_results.csv     # Full dataset
│   ├── department_summary.csv  # Summary report
│   └── dashboard.png           # Visual dashboard
└── README.md
```

## ⚙️ How to Run
```bash
git clone https://github.com/Varshini-BR/student-result-analyser.git
cd student-result-analyser
pip install -r requirements.txt
python student_analyser.py
```

## 📊 Sample Output
```
📊 STUDENT RESULT ANALYSIS REPORT
Total Students   : 200
Pass Rate        : 94.5%
Average %        : 67.23%
```

## 👩‍💻 Author
**Varshini B R** — Computer Science Engineering Graduate
- 📧 varshinibr13@gmail.com
- 🔗 [LinkedIn](https://www.linkedin.com/in/varshini-b-r-248767266)
