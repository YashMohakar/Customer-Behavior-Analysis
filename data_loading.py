import pandas as pd
df = pd.read_csv(r"C:\Users\hp\OneDrive\Desktop\project 2\customer_shopping_behavior.csv")
# print(df.head())
# print(df.info())
# print(df.describe())    #gives statistics for numbers only
# print(df.describe(include="all"))  #gives full summary including text columns


# print(df.isnull().sum())   #gives the sum null value in each column
# print(df.columns)       # use for finding all columns exact names
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
# print(df.isnull().sum())
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ","_")
# print(df.columns) 
df = df.rename(columns={"purchase_amount_(usd)":"purchase_amount"})   # we replace the column 
# print(df.columns) 

# create column age group 
df['age_group'] = pd.cut(df['age'],bins=[0, 18, 30, 50, 100],labels=['Teen', 'Young', 'Adult', 'Senior'])
# print(df[['age','age_group']].head (10))



#create column purchase_frequency_days:                               Convert text values into number of days
frequency_mapping = {
    "Fortnightly":14,
    "Weekly":7,
    "Monthly":30,
    "Quarterly":90,
    "Bi-Weekly":14,
    "Annually":365,
    "Every_3_Months":90
}
df["purchase_frequency_days"] = df["frequency_of_purchases"].map(frequency_mapping)
# print(df[['purchase_frequency_days','frequency_of_purchases']].head (10))


#we check discount applied column and promo code column:
# print(df[["discount_applied","promo_code_used"]].head(10))


""" we have to check that if discount is applied then promo code use or not because sometime discount is applied without promo code
    like seasonal discount """


# print((df["discount_applied"]==df["promo_code_used"]).all())      # true 


# if discount is applied then promo code is used so it is unused column  so delete that column

df = df.drop("promo_code_used",axis=1)  # promo_code_column is delete
# print(df.columns)   # check all columns name so ensure that column is delete or not




# SAVE THIS UPDATED DATABASE AS NEW DATABASE

# df.to_csv("customer_cleaned_data.csv", index=False)
df.to_csv(r"C:\Users\hp\OneDrive\Desktop\project 2\customer_cleaned_data.csv", index=False)