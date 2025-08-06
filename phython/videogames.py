# Import the pandas library for data manipulation
import pandas as pd

# Load the dataset from the CSV file into a pandas DataFrame
df = pd.read_csv("vgchartz-2024.csv")

# Print the original DataFrame
print(df)

# Print the total number of elements in the DataFrame
print(df.size)

# Print the dimensions (rows, columns) of the DataFrame
print(df.shape)

# Print a concise summary of the DataFrame, including data types and non-null values
df.info()

# Drop unnecessary columns from the DataFrame
# The 'img', 'developer', 'release_date', and 'last_update' columns are removed.
df.drop(["img", "developer", "release_date", "last_update"], axis=1, inplace=True)

# Print the DataFrame after dropping columns
print(df)

# Rename columns for better readability and consistency
df.rename(
    {
        "title": "Title",
        "console": "Console",
        "genre": "Genre",
        "publisher": "Publisher",
        "critic_score": "Critic_Score",
        "total_sales": "Total_Sales",
        "na_sales": "North_America_Sales",
        "jp_sales": "Japan_Sales",
        "pal_sales": "European_African_Sales",
        "other_sales": "Other_Sales",
    },
    axis=1,
    inplace=True,
)

# Print the DataFrame with renamed columns
print(df)

# Check for and print the number of missing values (NaN) in each column
print(df.isnull().sum())

# Print information about the 'Critic_Score' column
print(df["Critic_Score"].info)

# Remove duplicate rows from the DataFrame
df.drop_duplicates(inplace=True)

# Print the DataFrame after removing duplicates
print(df)

# Check for and print the number of missing values (NaN) again after removing duplicates
print(df.isna().sum())

# Fill missing values in float columns using linear interpolation
df[df.select_dtypes(include="float").columns] = df.select_dtypes(
    include="float"
).interpolate(method="linear")

# Print the DataFrame with filled missing values
print(df)

# Final check for missing values to confirm they have been handled
print(df.isna().sum())

# Save the cleaned DataFrame to a new CSV file named "Video_Game.csv"
# The 'index=False' argument prevents pandas from writing the DataFrame index as a column.
df.to_csv("Video_Game.csv", index=False)