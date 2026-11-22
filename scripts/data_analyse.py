###############DATA ANALYSIS####################

#%%
#####Initialisation of the project#####
!uv add openpyxl
import pandas as pd

#%%
####Test of Libraries#####
data_movie = [["Mission Impossible", 8.9], ["Roi Lion", 7.6], ["Mad Max", 6]]
df_movie = pd.DataFrame(data_movie, columns=["movie", "rating"])
print(df_movie)

#%%
# Data Extraction
df_sales1 = pd.read_csv("../data/Sales_MedicStore_part1.csv", sep=";")
df_sales2 = pd.read_csv("../data/Sales_MedicStore_part2.csv", sep=";")
df_mapping = pd.read_excel("../data/Mapping.xlsx")

#%%
# Data Visualization Sales Part 1
df_sales1

#%%
# Data Visualization Sales Part 2
df_sales2

#%%
# Data Visualization Mapping
df_mapping

#%%
# Concatenation of Sales Part 1 and Sales Part 2
df_sales = pd.concat([df_sales1, df_sales2])

#%%
# Verification of the concatenation
# We should have the sum of the number of rows of df_sales1 and df_sales2
print(df_sales1.shape)
print(df_sales2.shape)
print(df_sales.shape)
df_sales

#%%
# Merging the sales data with the mapping data PART1
# Let's find the common column between the two dataframes
print(df_sales.columns)
print(df_mapping.columns)

#%%
# Merging the sales data with the mapping data PART2
# Similar columns are Sub-Category
df_final = pd.merge(
    df_sales, df_mapping, left_on="Sub-Category", right_on="Sub-Category"
)
df_mapping

#%%
# Verification of the merging
# We should have the same number of rows as df_sales but more columns
print(df_sales.shape)
print(df_mapping.shape)
print(df_final.shape)
df_final

#%%
# Columns of the final dataframe
df_final.columns

#%%
# Computation of the total sales
df_final["Total Sales"] = df_final["Quantity"] * df_final["Unit Price"]
total_sales = sum(df_final["Total Sales"])
print("Total Sales: ", total_sales, "€")

#%%
####Answering Questions#####

#%%
# Number of lines and columns of the final dataframe vs the initial dataframes
print("df_sales1: ", df_sales1.shape)
print("df_sales2: ", df_sales2.shape)
print("df_sales: ", df_sales.shape)
print("df_mapping: ", df_mapping.shape)
print("df_final: ", df_final.shape)

#%%
# List of the columns of the final dataframe
df_final.columns

#%%
# Top 5 lines of the final data frame
df_final.head(5)

#%%
# Last 5 lines of the final data frame
df_final.tail(5)

#%%
# General statistics of the final data frame
df_final.describe(include="all")

#%%
# Numbers of orders
df_final["Order ID"].describe()
# 7886 orders in total but 3744 unique orders.

#%%
# Total Sales
sum(df_final["Quantity"])
# 29 896 units sold in total

#%%
# Top 3 customers by number of purchases by quantity
df_final["Customer Name"].value_counts().head(3)

#%%
# Total Sales for France
Sales_France = sum(df_final[df_final["Country"] == "France"]["Total Sales"])
print("Total Sales for France: ", Sales_France, "€")

#%%
# Comparing the total sales of France with the total sales of the whole dataset
Sales_France_percentage = (Sales_France / total_sales) * 100
print(
    f"Total Sales for France represent {Sales_France_percentage:.2f}% of the total sales"
)


#%% Create a disctionary to store the analysis results
dict_analysis = {
"how many lines are in Sales_MedicStore_part1.csv": df_sales1.shape[0],
"how many lines are in Sales_MedicStore_part2.csv": df_sales2.shape[0],
"how many lines are in Mapping.xlsx": df_mapping.shape[0],
"how many orders do we have": df_final["Order ID"].nunique(),
"what is the total sales amount": total_sales,
"What is the total Sales for France": Sales_France,
"How much does the total Sales for France represent compare to the total global Sales": Sales_France_percentage
}
# Convert the dictionary to a DataFrame for better visualization
df_analysis = pd.DataFrame(list(dict_analysis.items()), columns=['Question', 'Answer'])
df_analysis

#%%
#Export the analysis results to an Excel file
df_analysis.to_excel("../data/Analysis_Results.xlsx", index=False)


#%%
#Exporting the final dataframe to an Excel file
df_final.to_excel("../data/Final_Sales_Data.xlsx", index=False)

#%%
#Exporting tables of technical analysis to an Excel file
dict_technical_analysis={
    "What is the number of lines and columns in our original datasets and in our final dataset ?": {
        "Sales_MedicStore_part1.csv": df_sales1.shape,
        "Sales_MedicStore_part2.csv": df_sales2.shape,
        "Mapping.xlsx": df_mapping.shape,
        "Final Dataset": df_final.shape},
    "What are the column names in the final dataset ?": df_final.columns,
    "What are the top 5 lines of the final dataset ?": df_final.head(5),
    "What are the last 5 lines of the final dataset ?": df_final.tail(5),
    "What are the general statistics of the final dataset ?": df_final
}
df_technical_analysis= pd.DataFrame(list(dict_technical_analysis.items()), columns=['Question', 'Answer'])
df_technical_analysis.to_excel("../data/Technical_Analysis_Results.xlsx", index=False)
df_technical_analysis

#%%
dict_business_analysis={
    "What is the number of orders ?": df_final["Order ID"].nunique(),
    "What is the total sales amount ?": total_sales,
    "What are the top 3 customers by number of purchases by quantity ?": df_final["Customer Name"].value_counts().head(3).to_dict(),
    "What is the total Sales for France ?": Sales_France,
    "How much does the total Sales for France represent compare to the total global Sales ?": Sales_France_percentage
}
df_business_analysis= pd.DataFrame(list(dict_business_analysis.items()), columns=['Question', 'Answer'])
df_business_analysis.to_excel("../data/Business_Analysis_Results.xlsx", index=False)
df_business_analysis

# %%
