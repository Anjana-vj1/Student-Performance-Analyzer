
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("students.csv")


print("STUDENT DATA")
print(df)


print("\nMISSING VALUES")

print(df.isnull().sum())


print("\nFIRST FIVE STUDENTS")
print(df.head())


print("\nDATASET INFORMATION")
df.info()


subjects = ["Math", "Science", "English", "Computer"]

for subject in subjects:
    df[subject] = df[subject].fillna(df[subject].mean())

print("\nDATA AFTER HANDLING MISSING VALUES")
print(df)


df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

print("\nSTUDENT TOTAL AND AVERAGE")
print(df[["Name", "Total", "Average"]])



def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(calculate_grade)

print("\nSTUDENT GRADES")
print(df[["Name", "Average", "Grade"]])



topper = df.loc[df["Average"].idxmax()]

print("\nCLASS TOPPER")
print("Name:", topper["Name"])
print("Average:", topper["Average"])
print("Grade:", topper["Grade"])



plt.figure(figsize=(8, 5))

plt.bar(df["Name"], df["Average"])

plt.title("Student Average Marks")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")

plt.ylim(0, 100)

plt.show()



subject_avg = df[subjects].mean()

plt.figure(figsize=(8, 5))

plt.bar(subject_avg.index, subject_avg.values)

plt.title("Subject Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.ylim(0, 100)

plt.show()



grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7, 5))

plt.pie(grade_count.values,
        labels=grade_count.index,
        autopct="%1.1f%%")

plt.title("Student Grade Distribution")

plt.show()


df.to_csv("student_performance_report.csv", index=False)

print("Report saved successfully!")
