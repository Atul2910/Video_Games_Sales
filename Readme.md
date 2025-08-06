Video Game Sales Analysis
Author: Atul Kumar

This project cleans and prepares a video game sales dataset for analysis. The original dataset contains information about various video games, including their sales figures across different regions, console, genre, and critic scores.

Dataset
The dataset used is vgchartz-2024.csv. It includes the following columns:

img: Image URL of the game box art (dropped during cleaning).

title: The title of the video game.

console: The console the game was released on.

genre: The genre of the game.

publisher: The publisher of the game.

developer: The developer of the game (dropped during cleaning).

critic_score: The critic score for the game.

total_sales: Total worldwide sales in millions.

na_sales: Sales in North America in millions.

jp_sales: Sales in Japan in millions.

pal_sales: Sales in Europe, Australia, and other PAL regions in millions.

other_sales: Sales in other regions in millions.

release_date: The release date of the game (dropped during cleaning).

last_update: The last update date of the sales data (dropped during cleaning).

Cleaning and Preprocessing Steps
The Jupyter Notebook videogame.ipynb (converted to videogame.py) performs the following data cleaning and preprocessing steps:

Loading Data: The dataset vgchartz-2024.csv is loaded into a pandas DataFrame.

Column Dropping: Irrelevant columns such as img, developer, release_date, and last_update are removed from the DataFrame.

Column Renaming: Columns are renamed for clarity and consistency (e.g., title to Title, na_sales to North_America_Sales).

Handling Duplicates: Duplicate rows are identified and removed from the dataset.

Handling Missing Values: Missing values in the numerical columns (Critic_Score, Total_Sales, North_America_Sales, Japan_Sales, European_African_Sales, Other_Sales) are filled using linear interpolation.

Saving Cleaned Data: The cleaned and preprocessed data is saved to a new CSV file named Video_Game.csv.

Files in this Repository
videogame.ipynb: The original Jupyter Notebook with the data cleaning process.

videogame.py: The Python script converted from the Jupyter Notebook.

vgchartz-2024.csv: The raw dataset used for the analysis.

Video_Game.csv: The cleaned dataset after running the preprocessing script.

How to Use
Place the vgchartz-2024.csv file in the same directory as the Python script.

Run the videogame.py script.

The script will generate a new file named Video_Game.csv containing the cleaned data.