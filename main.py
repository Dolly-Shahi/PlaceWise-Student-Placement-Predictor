import pandas as pd
df = pd.read_csv("placementdata.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.isnull().sum())
# Check duplicate records
print("Duplicate rows:", df.duplicated().sum())

# Check data types
print(df.dtypes)

# Statistical summary
print(df.describe())

# Count placed and unplaced students
print(df["PlacementStatus"].value_counts())

# Calculate placement percentage
print(df["PlacementStatus"].value_counts(normalize=True) * 100)

import matplotlib.pyplot as plt

# Graph 1 - Placement distribution
df["PlacementStatus"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    colors=["#D8B4FE", "#8B5CF6"],
    startangle=90
)

plt.title("Student Placement Distribution")
plt.ylabel("")
plt.show()
plt.close()

# Graph 2 - Average CGPA by placement
df.groupby("PlacementStatus")["CGPA"].mean().plot(
    kind="bar",
    color=["#D8B4FE", "#8B5CF6"]
)

plt.title("Average CGPA by Placement Status")
plt.xlabel("Placement Status")
plt.ylabel("Average CGPA")
plt.xticks(rotation=0)
plt.show()
plt.close()

# Graph 3 - Internships vs placement rate
placement_rate = df.groupby("Internships")[
    "PlacementStatus"
].apply(lambda x: (x == "Placed").mean() * 100)

placement_rate.plot(
    kind="bar",
    color="#A78BFA"
)

plt.title("Internships vs Placement Rate")
plt.xlabel("Number of Internships")
plt.ylabel("Placement Rate (%)")
plt.xticks(rotation=0)
plt.show()
plt.close()
