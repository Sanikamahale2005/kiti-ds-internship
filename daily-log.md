# Day 1 – Internship Daily Log

**Name:** Sanika Mahale  
**Internship:** Data Science Internship  
**Organization:** Kumar Infotec  
**Day:** 01

## Tasks Completed

1. Installed Anaconda and verified the Python version.
2. Launched JupyterLab successfully.
3. Installed VS Code along with Python and Jupyter extensions.
4. Installed Git and configured GitHub.
5. Created and cloned the internship repository.
6. Practiced basic Git commands such as `git clone`, `cd`, `ls`, `pwd`, and `git status`.
7. Created the required internship folder structure.
8. Created my first Jupyter Notebook named `hello_data_science.ipynb`.
9. Checked the Python version using `sys.version`.
10. Calculated the total internship duration as 72 working days.
11. Updated the repository README file.

## Key Learnings

- Understood the basics of Git and GitHub.
- Learned how to manage project folders using the terminal.
- Practiced working with Jupyter Notebook.
- Understood how to organize internship work in a GitHub repository.


## Day 2 — 2026-12-10 (DS-M1-T02: Variables, Data Types & Operators)

### Today's Work
- Completed the 10 Python basics exercises in `month-1/week-1/day-02/python_basics.ipynb`, practising variables, data types, operators, string methods, slicing, and Boolean logic.
- Learned how to format clean outputs with f-strings for the Introduction Card and GST Invoice Generator.
- Explored how Python handles type casting and rounding—especially `round(2.5)` giving `2` (Banker's Rounding) and `bool("0")` returning `True`.

### Challenges
- At first it felt weird that `int(3.99)` gives `3` instead of `4`, and `round(2.5)` rounds down to `2` while `round(3.5)` rounds up to `4`.
- Getting the parentheses right in the stipend eligibility condition so `and` and `or` evaluate in the intended order.

### Questions
- When working with money or invoices in real projects, is `float` with `:.2f` good enough or should we use Python's `decimal` module?

  ## Day 3 - 2026-12-11 (DS-M1-T03: Control Flow)

### Today's Work
- Completed all 10 exercises in `month-1/week-1/day-03/control_flow.ipynb`.
- Practised `if`, `elif`, `else`, `for` loops, `while` loops, and `break` through tasks like Grade Calculator, BMI Category, DataScience, Multiplication Table, Prime Numbers, Digit Operations, Number Guessing Game, Star Pattern, Electricity Bill, and ATM Simulator.

### Challenges
- Initially mixed up the order of `if` and `elif` conditions in Grade Calculator and DataScience.
- Took some time to understand how `while` loop extracts digits using `% 10` and `// 10`, and how spaces work in the star pyramid.

### Questions
- What happens if a user enters text instead of a number in `int(input())`, and how can we handle that without an error?


## Day 4 – December 12, 2026
**Topic:** Data Structures – Lists, Tuples, Sets & Dictionaries (`DS-M1-T04`)

### What I Completed Today
- Completed all 10 exercises covering Python's core data structures: Lists, Tuples, Sets, and Dictionaries.
- Practiced list operations (loops for min/max/sum, removing duplicates while keeping order) and built a word frequency counter using dictionaries.
- Worked on set operations (union, intersection, difference), tuple unpacking for city coordinates, student marks analytics, dictionary inversion, a basic inventory management system, and matrix transposition using both loops and `zip()`.
- Reflected on real-world use cases for each data structure.

### Challenges Faced
- Inverting a dictionary when multiple students belong to the same city required storing values as lists instead of overwriting keys.
- Understanding how `zip(*matrix)` unpacks rows to transpose a nested list took a little practice.

### Questions or Doubts
- None for today; ready to move on to the next module.

- ## Day 5 – December 16, 2026
**Topic:** Skills & Week 1 Reflection (`what_i_know_and_learn.ipynb`)

### What I Completed Today
- Created `what_i_know_and_learn.ipynb` summarizing my technical background, projects, and Week 1 learnings (control flow, lists, tuples, sets, and dictionaries).
- Wrote a Python progress tracker script using lists, dictionaries, and loops to summarize my Week 1 tasks.


#### Questions or Doubts
- None for today; Week 1 tasks are complete.

- ## Day 05 - 2026-12-16 (Task ID: DS-M1-T07)
- **Topic:** File Handling & Exceptions (Text, CSV, JSON, Try-Except)
-

- **Completed:**
  - Generated 200 raw sales records with intentional anomalies in `sales_raw.csv`.
  - Built and executed `clean_sales.py` to validate data, handle exceptions, and separate valid records into `sales_clean.csv` and invalid records with reasons into `sales_rejected.csv`.
  - Aggregated category-wise and city-wise revenue metrics into `summary.json` and logged execution timestamps into `run_log.txt`.
  - Completed hands-on exercises for Text (`r`, `w`, `a`), CSV, JSON, and Exception Handling (`FileNotFoundError`, `ValueError`, `ZeroDivisionError`) in `file_handling.ipynb`.

## Day 09 - DS-M1-T09: NumPy I (Arrays, Indexing & Vectorisation)
**Date:** December 18, 2026

### Work Completed
- Created `month-1/week-2/day-09/numpy_basics.ipynb` covering all 7 parts (A–G).
- Implemented array creation (`arange`, `zeros`, `eye`, `linspace`, `rng.integers`) and inspected `shape`, `ndim`, `dtype`, and `size`.
- Performed 2D indexing, slicing, fancy indexing (corners), and boolean masking on a 6x6 matrix.
- Demonstrated array manipulation (`reshape`, `flatten`, `ravel`, `transpose`, `concatenate`, `vstack`, `hstack`, `split`).
- Verified memory behavior of views vs. copies using slicing and `.copy()`.
- Benchmarked Python loops vs. list comprehension vs. NumPy vectorization on 1,000,000 random numbers using `time.perf_counter()`.
- Simulated and analyzed 365 days of Mumbai temperature data (`rng.normal`, `argmax`, `argmin`, boolean masking, and 7-day rolling average with `np.convolve`).
- Added conceptual explanations in Markdown for all 10 required questions.

### Challenges Faced
- Keeping track of 0-based indexing while extracting specific rows, columns, and the central 2x2 block.
- Remembering which array manipulation operations return a view vs. a copy.

### Concepts Understood
- Why NumPy arrays are faster than Python lists (C-level execution, contiguous memory, homogeneous dtype).
- Difference between modifying a view (affects original) and a copy (independent).
- Using `np.argmax()`, `np.argmin()`, boolean masking, and `np.convolve()` for data analysis.



## Date: December 19, 2026

### What I Completed Today
- **Exercise 4 (Dice Roll Simulation):** Simulated rolling two six-sided dice 100,000 times using NumPy, calculated the sum, estimated simulated probabilities, compared them with theoretical probabilities in a formatted table, and explained why small differences occur (randomness / Law of Large Numbers).
- **Exercise 5 (Monte Carlo Simulation – Estimating π):** Estimated π using random points inside a unit square and quarter circle across multiple sample sizes (100 to 1,000,000), calculated the absolute error, and observed how accuracy improves as the number of points increases.
- **Exercise 6 (Correlation – Study Hours vs Exam Scores):** Generated a synthetic dataset of 100 students, calculated the correlation coefficient using `np.corrcoef()`, and interpreted the strong positive relationship between study hours and exam scores.
- **Exercise 7 (Matrix Mathematics – Store Revenue Analysis):** Understood the logic and concepts behind using matrix multiplication (`@`) to calculate revenue across 4 stores and 3 products.

## Day 13 – 23 December 2026

**Task ID:** DS-M1-T13

**Task:** Pandas Manipulation – GroupBy, Apply & Pivot Tables

### Work Completed
- Analyzed the Sample Superstore dataset.
- Completed all 12 business analysis questions.
- Performed regional, product and category analysis.
- Analyzed discounts and loss-making sub-categories.
- Calculated monthly sales trends and YoY growth.
- Identified top customers and shipping performance.
- Created pivot tables and customer segment analysis.

### Concepts Learned
- GroupBy and named aggregation
- Pivot tables
- Boolean filtering
- Discount binning using pd.cut()
- Date handling using datetime
- pct_change(), nunique() and idxmax()

### Key Findings
- November had the highest average monthly sales.
- West was the most profitable region.
- Copiers generated the highest sub-category profit.
- Tables recorded the largest overall loss.

### Challenges
- Understanding discount bin boundaries.
- Counting unique orders instead of product rows.
- Calculating year-over-year growth corr.

**Status:** Completed
## Day 14 - Data Cleaning
Date: 24 December 2026

### Completed
- Data profiling and missing value analysis.
- Age, Embarked and Cabin cleaning.
- Fare outlier detection using IQR.
- Feature creation and data type conversion.
- Cleaning log and cleaned CSV export.
- Reusable clean_titanic() function.

### Challenges
- Selecting the best age imputation strategy.
- Deciding whether to remove or retain outliers.
## Day 15 – 26 December 2026

**Task:** DS-M1-T15 – Combining & Reshaping Data

### Completed
- Loaded and inspected six Olist datasets.
- Created a relationship diagram.
- Created order-level and item-level tables using merge.
- Identified unmatched order and payment records.
- Converted timestamps and calculated delivery days and late deliveries.
- Calculated monthly orders, revenue and 3-month rolling averages.
- Identified the top 10 product categories and states.
- Converted wide data into long format using melt.
- Saved the processed order-level CSV (22.40 MB).
- Restarted the kernel and verified notebook execution.


### Doubts
- No pending doubts at the time of submission.

### AI Assistance
I used ChatGPT for step-by-step guidance, code examples, debugging and Markdown explanations. I executed and verified the code in JupyterLab.

**Status:** Completed



## Day 16 – Visualisation with Matplotlib

**Date:** 28 December 2026  
**Task ID:** DS-M1-T16  
**Dataset:** Sample Superstore

### Tasks Completed

- Created a monthly sales line chart with a 3-month rolling average.
- Created a sorted horizontal bar chart highlighting loss-making sub-categories in red.
- Compared normal and logarithmic histograms for order sales distribution.
- Created a scatter plot of discount against profit with category-wise colours.
- Created a grouped bar chart comparing regional sales across categories.
- Combined four charts into a 2×2 dashboard with an overall title.
- Created bad and corrected bar charts to understand misleading visualisations.

### Concepts Learned

- Matplotlib Object-Oriented API
- Line, Bar, Histogram and Scatter Plots
- Monthly Resampling and Rolling Average
- Normal and Logarithmic Scales
- Subplots and Dashboard Creation
- Chart Formatting and Honest Data Visualisation
- Saving Charts as PNG Files


### AI Assistance Declaration

Used ChatGPT for concept explanations and observation drafting.

## Day 17 – 29 December 2026

**Task:** DS-M1-T17 – Seaborn & Data Storytelling

### What I completed today

- Used the cleaning function from Day 14 to prepare the Titanic dataset.
- Created histograms, box plots, count plots and bar plots using Seaborn.
- Analysed survival rates based on gender, passenger class, embarkation port, family status and title.
- Used catplot to compare passenger class and gender together.
- Created age groups using `pd.cut()` and analysed their survival rates.
- Created a correlation heatmap to understand relationships between features.
- Selected five charts and wrote a short data story about Titanic survival.

### Questions or doubts

- How do we choose the best chart for different types of data?
- How can we make data stories more effective for business decisions?

### Key learning

Today I learned that data visualisation is not just about creating charts. It is also about understanding patterns, explaining findings and presenting them in a meaningful way.

## Day 19 – Descriptive Statistics

**Date:** 31 December 2026
**Task ID:** DS-M1-T19
**Week:** 4
**Status:** Completed

### Tasks Completed

- Calculated 10 descriptive statistics using Pandas.
- Created a custom stats_utils.py module.
- Compared custom statistical results with Pandas.
- Plotted histograms with mean and median lines.
- Compared student scores by gender, lunch type
  and test preparation course.
- Created Pearson and Spearman correlation heatmaps.
- Demonstrated nonlinear relationships using y = x².
- Explained correlation vs causation with three
  everyday Indian examples.

### What I Learned

- Mean, median, mode and measures of dispersion.
- Skewness and kurtosis.
- Creating and importing custom Python modules.
- Pearson and Spearman correlation.
- Limitations of correlation.
- Correlation does not imply causation.

### Challenges Faced

- The Week 1 stats_utils.py module was unavailable,
  so I created a new statistics module.
- Understanding skewness and kurtosis formulas.
- Interpreting correlation results correctly.

### Doubts / Areas for Improvement

- When to use Pearson and Spearman correlation.
- Identifying nonlinear relationships in real datasets.
- Understanding advanced statistical formulas.

### Deliverables

- descriptive_stats.ipynb
- stats_utils.py

### What I Completed Today

- Learned the fundamental rules of probability.
- Compared mathematical probability with 100,000 simulations.
- Applied Bayes' Theorem to real-world problems.
- Practised Binomial and Poisson distributions.
- Calculated Normal distribution probabilities and percentiles.
- Visualised the 68-95-99.7 empirical rule.
- Demonstrated the Central Limit Theorem using 5,000 samples.
- Created probability plots using Matplotlib and SciPy.

### Challenges Faced

- Understanding the difference between PMF, PDF, CDF and PPF.
- Identifying when to use the complement rule.
- Understanding the difference between sample size and number of samples.
- Understanding how sample size affects standard error.

### Questions or Doubts

- How can we select the appropriate probability distribution for real-world data?
- How large should a sample be for the Central Limit Theorem to work effectively?

### Key Learnings

I learned how probability distributions help us understand
uncertainty and predict possible outcomes. I also learned
how increasing the sample size reduces the variability
of sample means.

### Tools and Libraries Used

- Python
- NumPy
- SciPy
- Matplotlib
- Jupyter Notebook


### What I Completed Today

- Calculated 95% confidence intervals using the
  formula method and bootstrapping.
- Performed 2,000 bootstrap resamples.
- Conducted Welch's t-test to compare math scores.
- Calculated mean differences and Cohen's d.
- Performed one-way ANOVA to compare education groups.
- Applied the Chi-Square test of independence.
- Simulated an A/B test with 16,000 users.
- Calculated conversion rates, lift and confidence intervals.
- Simulated 1,000 A/A tests to demonstrate the peeking problem.

### Challenges Faced

- Understanding the difference between standard
  deviation and standard error.
- Selecting the appropriate statistical test.
- Understanding p-values and hypothesis testing.
- Calculating and interpreting effect sizes.
- Understanding how repeated testing increases
  false positive rates.

### Questions or Doubts

- How can we determine the required sample size
  for an A/B test?
- How can we monitor experiments without increasing
  false positive rates?
- When should non-parametric tests be preferred?

### Key Learnings

I learned how to use sample data to draw conclusions
about populations and make data-driven decisions.

I also learned that statistical significance does
not always imply practical importance.

### Tools and Libraries Used

- Python
- Pandas
- NumPy
- SciPy
- Statsmodels
- Matplotlib
- Jupyter Notebook