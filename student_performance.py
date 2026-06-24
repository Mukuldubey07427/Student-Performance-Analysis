import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# LOAD DATA
df = pd.read_csv("student_performance_DATA.csv")
print("DATASET PREVIEW")
print(df.head())
print(df.tail())

# DATA INFO
print("\nDATASET INFO")
print(df.info())
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# MISSING VALUES
print("\nMISSING VALUES")
print(df.isnull().sum())
df.fillna(0, inplace=True)
# NUMPY ANALYSIS
avg_marks = np.mean(df["Marks"])
max_marks = np.max(df["Marks"])
min_marks = np.min(df["Marks"])

print("\nAVERAGE MARKS :", avg_marks)
print("HIGHEST MARKS :", max_marks)
print("LOWEST MARKS  :", min_marks)

# TOPPER
topper = df.loc[df["Marks"].idxmax()]
print("\nTOPPER DETAILS")
print(topper)


# TOP 3 STUDENTS
print("\nTOP 3 STUDENTS")
top3 = df.nlargest(3, "Marks")
print(top3[["Name", "Marks"]])

# GENDER ANALYSIS
gender_avg = df.groupby("Gender")["Marks"].mean()
print("\nGENDER WISE AVERAGE MARKS")
print(gender_avg)

# CORRELATION
print("\nCORRELATION MATRIX")
print(df[["Attendance", "Study_Hours", "Marks"]].corr())

# STUDENTS ABOVE 80
high_scorers = df[df["Marks"] > 80]
print("\nSTUDENTS ABOVE 80 MARKS")
print(high_scorers[["Name", "Marks"]])


# VISUALIZATIONS
plt.figure(figsize=(12,8))

# Graph 1
plt.subplot(2,2,1)
plt.scatter(df["Study_Hours"], df["Marks"],color='g',marker='^')
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")

# Graph 2
plt.subplot(2,2,2)
plt.scatter(df["Attendance"], df["Marks"],color='red',marker='o')
plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")

# Graph 3
plt.subplot(2,2,3)
gender_avg.plot(kind="bar",color='y')
plt.title("Average Marks by Gender")
plt.ylabel("Marks")

# Graph 4
plt.subplot(2,2,4)
plt.hist(df["Marks"], bins=5,color='m')
plt.xlabel("Marks")
plt.ylabel("Students")
plt.title("Marks Distribution")
plt.grid(axis='y', linestyle='-', alpha=0.5)

plt.tight_layout()
plt.show()


# FINAL INSIGHTS

print("\nFINAL INSIGHTS")

print(f"Average Marks : {avg_marks}")
print(f"Highest Marks : {max_marks}")
print(f"Lowest Marks  : {min_marks}")
print(f"Topper        : {topper['Name']}")
print(f"Students Above 80 Marks : {len(high_scorers)}")