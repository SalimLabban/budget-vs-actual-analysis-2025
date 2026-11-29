# budget-vs-actual-analysis-2025
2025 Budget vs. Actual Analysis

This project examines why a simulated company's 2025 operating profit fell below budget, which departments and accounts contributed most to the operating expense overrun, and which overruns recurred throughout the year.

Findings

Operating profit fell 30.1% below budget. Actual operating profit was $618,129.33 against a budget of $884,503.56, a shortfall of $266,374.23. Revenue exceeded budget by $95,410.93, while cost of goods sold and operating expenses exceeded budget by $126,464.06 and $235,321.10, respectively.

R&D Payroll was the largest operating expense overrun. Operating expenses exceeded the 2025 budget by $235,321.10. The largest department–account overrun was R&D Payroll, which reached $1,000,644.30 against a budget of $922,002.48. The $78,641.82 difference accounted for 33.4% of the total operating expense overrun. Payroll also drove the next three largest overruns, in Marketing, Sales, and G&A.

R&D Payroll and R&D Software exceeded their monthly budgets by at least 5% in all 12 months. Marketing Travel crossed the same threshold in 10 months. R&D Payroll had its largest monthly dollar gap in September.

Exploratory analysis 
![Distribution of 2025 budget variances](Figure_2.png)

![R&D Payroll monthly budget vs. actual](Figure_1.png)

Across 420 monthly department–account records, the median variance was $382.20 and the mean was $1,088.56. Most dollar gaps clustered near zero, with a longer tail on the positive side. Budget and Actual had a Pearson correlation of 0.999. Records with larger budgets generally had larger actual amounts, while the variance analysis measured the gaps between them.





Workflow

Python: Validated the source figures, corrected three one-cent differences in dollar variance, analyzed annual performance and monthly overruns, and generated the charts.

Excel: Used a PivotTable to verify that R&D Payroll was $78,641.82 above budget, matching Python and Tableau.

Tableau: Built an interactive dashboard and a three-point story covering the profit shortfall, the largest expense overruns, and recurring overruns.

Reproduce the analysis

The repository includes fpa_budget_actual_enriched.csv. Keep it in the same folder as Budget.py. Open a terminal in that folder and run:

python -m pip install pandas numpy seaborn matplotlib
python Budget.py
