import pandas as pd
import matplotlib.pyplot as plt

# 1. Create Dataset
data = {
    'StudentID': [1, 2, 3, 4, 5, 6, 7, 8],
    'Department': ['IT', 'CSE', 'IT', 'ECE', 'CSE', 'IT', 'ECE', 'CSE'],
    'StudyHours': [2, 4, 3, 1, 5, 4, 2, 6],
    'Attendance': [75, 90, 82, 60, 95, 88, 70, 98],
    'AssignmentScore': [65, 85, 75, 50, 92, 80, 62, 96],
    'Marks': [58, 82, 70, 45, 90, 78, 55, 94]
}

df = pd.DataFrame(data)

print("STUDENT PERFORMANCE DATA")
print(df)


# 2. Inspect the Data
print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDescriptive Statistics:")
print(df.describe())


# 3. Visualize the Data

# Histogram of Marks
plt.figure(figsize=(6, 4))
plt.hist(df['Marks'], bins=5, edgecolor='black')
plt.title('Distribution of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Number of Students')
plt.show()


# Bar Chart - Average Marks by Department
avg_marks = df.groupby('Department')['Marks'].mean()

plt.figure(figsize=(6, 4))
avg_marks.plot(kind='bar', edgecolor='black')
plt.title('Average Marks by Department')
plt.xlabel('Department')
plt.ylabel('Average Marks')
plt.show()


# Scatter Plot - Study Hours vs Marks
plt.figure(figsize=(6, 4))
plt.scatter(df['StudyHours'], df['Marks'])
plt.title('Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.show()


# Box Plot of Marks
plt.figure(figsize=(6, 4))
plt.boxplot(df['Marks'])
plt.title('Box Plot of Marks')
plt.ylabel('Marks')
plt.show()


# 4. Relationships and Findings

# Correlation Matrix
print("\nCorrelation Matrix:")
print(df[['StudyHours', 'Attendance',
          'AssignmentScore', 'Marks']].corr())


# Department-wise Statistics
print("\nDepartment-wise Marks:")
print(df.groupby('Department')['Marks']
      .agg(['count', 'mean', 'median']))


# 5. Initial Observations
print("\nINITIAL OBSERVATIONS")

print("1. Students with more study hours generally have higher marks.")

print("2. Attendance and marks show a positive relationship.")

print("3. Assignment scores are positively associated with marks.")

print("\nEDA PROJECT COMPLETED SUCCESSFULLY!")
