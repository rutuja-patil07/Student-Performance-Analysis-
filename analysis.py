
import pandas as pd

# Read student data
df = pd.read_csv("students.csv")

# Display data
print("Student Data:")
print(df)

# Calculate average marks
df["Average"] = df[
    ["Maths", "Science", "English"]
].mean(axis=1)

print("\nAverage Marks:")
print(df[["Name", "Average"]])

# Find highest scorer
topper = df.loc[df["Average"].idxmax()]

print("\nTopper:")
print(topper["Name"])

# Pass or Fail
df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 50 else "Fail"
)

print("\nFinal Result:")
print(df[["Name", "Average", "Result"]])
