import polars as pl

# Sample developer activity data
data = {
    "developer": ["Alex", "Sam", "Alex", "Sam"],
    "event": ["coding", "meeting", "coding", "notification"],
    "duration_minutes": [60, 30, 45, 10]
}

# Create a Polars DataFrame
df = pl.DataFrame(data)

# Display all activity
print("All Developer Activity:")
print(df)

# Find coding activities only
coding = df.filter(pl.col("event") == "coding")

print("\nCoding Activities:")
print(coding)

# Calculate total coding time per developer
result = (
    coding
    .group_by("developer")
    .agg(
        pl.col("duration_minutes").sum().alias("total_coding_minutes")
    )
)

print("\nTotal Coding Time:")
print(result)

# Calculate activity metrics for each developer
summary = df.group_by("developer").agg(
    pl.col("duration_minutes").sum().alias("total_activity_minutes"),

    pl.when(pl.col("event") == "coding")
    .then(pl.col("duration_minutes"))
    .otherwise(0)
    .sum()
    .alias("coding_minutes")
)

# Calculate coding share percentage
summary = summary.with_columns(
    (
        pl.col("coding_minutes") /
        pl.col("total_activity_minutes") * 100
    ).round(2).alias("coding_share_percent")
)

print("\nDeveloper Activity Summary:")
print(summary)