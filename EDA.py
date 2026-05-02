# 1. Summary statistics for at least 2 quantitative variables, 2 ordinal variables, and 2 categorical variables. 
# 2. Distribution / Frequency visualizations for each variable included #1. 
# 3. Three visualizations investigating potential relationships between two (or more) variables in the data. 
# 4. Three testable hypotheses about the subject matter, informed by your EDA. 

import pandas as pd
import matplotlib.pyplot as plt

# Load the data with proper settings
df = pd.read_csv('student.csv', sep=';')

# Remove quotes from column names if they exist
df.columns = df.columns.str.replace('"', '')

#summary statistics
#quantitative vars: age, balance
print(f"\nAge:")
print(f"mean:{df['age'].mean():.2f}")
print(f"median:{df['age'].median():.2f}")
print(f"minimum:{df['age'].min()}")
print(f"Q1 (25%):{df['age'].quantile(0.25):.2f}")
print(f"Q3 (75%):{df['age'].quantile(0.75):.2f}")
print(f"maximum:{df['age'].max()}")

print(f"\nFailures:")
print(f"mean:{df['failures'].mean():.2f}")
print(f"median:{df['failures'].median():.2f}")
print(f"minimum:{df['failures'].min()}")
print(f"Q1 (25%):{df['failures'].quantile(0.25):.2f}")
print(f"Q3 (75%):{df['failures'].quantile(0.75):.2f}")
print(f"maximum:{df['failures'].max()}")

#categorical vars: job, education
print("\nReason:")
print(f"frequency:")
print(df['reason'].value_counts())
print(f"\nmode: {df['reason'].mode()[0]}")
print(f"total categories: {df['reason'].nunique()}")

print("\nHigher:")
print(f"frequency:")
print(df['higher'].value_counts())
print(f"\nmode: {df['higher'].mode()[0]}")
print(f"total categories: {df['higher'].nunique()}")

#ordinal vars: studytime, freetime
print("\nStudytime(weekly):")
print("1 = <2 hours, 2 = 2-5 hours, 3 = 5-10 hours, 4 = >10 hours")
print(f"\nFrequency distribution:")
print(df['studytime'].value_counts().sort_index().to_string())
print(f"mode:{df['studytime'].mode()[0]}")

print("\nFreetime:")
print("1 = very low, 2 = low, 3 = medium, 4 = high, 5 = very high")
print(f"\nFrequency distribution:")
print(df['freetime'].value_counts().sort_index().to_string())
print(f"mode:{df['freetime'].mode()[0]}")

#helper function for consistent axis formatting
def style_ax(ax, title, xlabel, ylabel):
    ax.set_title(title, fontsize=13, fontweight='bold', pad=10)
    ax.set_xlabel(xlabel, fontsize=11)
    ax.set_ylabel(ylabel, fontsize=11)
    ax.tick_params(axis='both', labelsize=10)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

#shared labels for studytime used across figures
studytime_labels = ['< 2 hrs', '2-5 hrs', '5-10 hrs', '> 10 hrs']

#visualizations
#quantitative variables
fig, axes = plt.subplots(1, 2, figsize=(12, 6))
fig.suptitle('Distribution of Quantitative Variables', fontsize=16, fontweight='bold', y=1.0)

# Age - Histogram
axes[0].hist(df['age'], bins=range(15, 24), edgecolor='black', color='steelblue', alpha=0.85)
style_ax(axes[0], 'Age Distribution', 'Age (years)', 'Number of Students')
axes[0].set_xticks(range(15, 23))

# Failures - Bar chart with integer x-axis ticks
failure_counts = df['failures'].value_counts().sort_index()
axes[1].bar(failure_counts.index, failure_counts.values, width=0.6, edgecolor='black', color='steelblue', alpha=0.85)
style_ax(axes[1], 'Distribution of Past Class Failures', 'Number of Past Failures', 'Number of Students')
axes[1].set_xticks([0, 1, 2, 3])
axes[1].set_xticklabels(['0', '1', '2', '3'])

plt.tight_layout()
plt.savefig('quantitative_visualizations.png', dpi=150, bbox_inches='tight')
plt.close()

#categorical and ordinal variables
fig, axes = plt.subplots(2, 2, figsize=(14, 11))
fig.suptitle('Distribution of Categorical and Ordinal Variables', fontsize=16, fontweight='bold', y=1.0)

# Reason - Bar chart
reason_label_map = {'course': 'Course\nPreference', 'home': 'Proximity\nto Home',
                    'reputation': 'School\nReputation', 'other': 'Other'}
reason_counts = df['reason'].value_counts()
reason_display = [reason_label_map.get(i, i) for i in reason_counts.index]
axes[0, 0].bar(reason_display, reason_counts.values, edgecolor='black')
style_ax(axes[0, 0], 'Reason for Choosing School', 'Reason', 'Number of Students')

# Higher - Bar chart
higher_counts = df['higher'].value_counts()
higher_display = ['Yes' if i == 'yes' else 'No' for i in higher_counts.index]
axes[0, 1].bar(higher_display, higher_counts.values, edgecolor='black')
style_ax(axes[0, 1], 'Wants to Pursue Higher Education', 'Response', 'Number of Students')

# Studytime - Bar chart with string labels to avoid decimal x-axis
studytime_counts = df['studytime'].value_counts().sort_index()
axes[1, 0].bar(studytime_labels, studytime_counts.values, edgecolor='black')
style_ax(axes[1, 0], 'Weekly Study Time', 'Hours Studied per Week', 'Number of Students')

# Freetime - Bar chart
freetime_counts = df['freetime'].value_counts().sort_index()
freetime_display = ['Very Low', 'Low', 'Medium', 'High', 'Very High']
axes[1, 1].bar(freetime_display, freetime_counts.values, edgecolor='black')
style_ax(axes[1, 1], 'Free Time After School', 'Amount of Free Time', 'Number of Students')
axes[1, 1].tick_params(axis='x', labelsize=9)

plt.tight_layout()
plt.savefig('categorical_ordinal_visualizations.png', dpi=150, bbox_inches='tight')
plt.close()

#potential relationships
#three visualizations
fig, axes = plt.subplots(1, 3, figsize=(18, 7))
fig.suptitle('Relationships Between Variables', fontsize=16, fontweight='bold', y=1.0)

# Visualization 1: Studytime vs Failures
# study time vs failures - string labels on x-axis to avoid numeric codes
studytime_groups = df.groupby('studytime')['failures'].mean()
axes[0].bar(studytime_labels, studytime_groups.values, edgecolor='black', color='steelblue', alpha=0.85)
style_ax(axes[0], 'Study Time vs. Average Past Failures', 'Hours Studied per Week', 'Average Number of Past Failures')
axes[0].set_ylim(0, studytime_groups.max() * 1.3)
for i, v in enumerate(studytime_groups.values):
    axes[0].text(i, v + 0.01, f'{v:.2f}', ha='center', va='bottom', fontsize=10)

# Visualization 2: Higher Education vs Studytime
# higher education vs study time
higher_groups = df.groupby('higher')['studytime'].mean()
h_labels = ['No' if k == 'no' else 'Yes' for k in higher_groups.index]
axes[1].bar(h_labels, higher_groups.values, edgecolor='black', color='lightgreen')
style_ax(axes[1], 'Higher Education Goal vs. Average Study Time', 'Wants Higher Education', 'Average Study Time (1 = < 2 hrs, 4 = > 10 hrs)')
axes[1].set_ylim(0, higher_groups.max() * 1.3)
for i, v in enumerate(higher_groups.values):
    axes[1].text(i, v + 0.02, f'{v:.2f}', ha='center', va='bottom', fontsize=10)

# Visualization 3: Age vs Failures
# age vs failures - fixed bar width to avoid striped bars at sparse ages
age_groups = df.groupby('age')['failures'].mean()
axes[2].bar(age_groups.index, age_groups.values, width=0.6, edgecolor='black', color='lightcoral')
style_ax(axes[2], 'Age vs. Average Past Failures', 'Student Age (years)', 'Average Number of Past Failures')
axes[2].set_xticks(age_groups.index)
axes[2].set_xticklabels([str(a) for a in age_groups.index], fontsize=9)
axes[2].set_ylim(0, age_groups.max() * 1.3)
for age, v in age_groups.items():
    axes[2].text(age, v + 0.03, f'{v:.2f}', ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig('relationship_visualizations.png', dpi=150, bbox_inches='tight')
plt.close()