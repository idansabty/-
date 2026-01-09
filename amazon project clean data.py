import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# קריאת הקובץ
df = pd.read_csv('amazon.csv')

# הצגת הערכים הייחודיים בעמודת 'discounted_price' לפני ניקוי
print("Before cleaning:")
print(df['discounted_price'].unique())

# הסרת סימן הרופי '₹' ופסיקים מהמחיר
df['discounted_price'] = df['discounted_price'].str.replace('₹', '', regex=True)  # הסרת סימן הרופי
df['discounted_price'] = df['discounted_price'].str.replace(',', '', regex=True)  # הסרת פסיקים

# המרת הערכים למספרים
df['discounted_price'] = pd.to_numeric(df['discounted_price'], errors='coerce')

# הצגת הערכים הייחודיים לאחר הניקוי
print("\nAfter cleaning:")
print(df['discounted_price'].unique())

# הצגת המידע על הנתונים
print("\nData types after cleaning:")
print(df.dtypes)

# בדיקה אם יש ערכים חסרים לאחר הניקוי
print("\nMissing values after cleaning:")
print(df.isnull().sum())
print("Before cleaning:")
print(df['actual_price'].unique())

# הסרת סימן הרופי '₹' ופסיקים מהמחיר
df['actual_price'] = df['actual_price'].str.replace('₹', '', regex=True)  # הסרת סימן הרופי
df['actual_price'] = df['actual_price'].str.replace(',', '', regex=True)  # הסרת פסיקים

# המרת הערכים למספרים
df['actual_price'] = pd.to_numeric(df['actual_price'], errors='coerce')

# הצגת הערכים הייחודיים לאחר הניקוי
print("\nAfter cleaning:")
print(df['actual_price'].unique())

# הצגת המידע על הנתונים
print("\nData types after cleaning:")
print(df.dtypes)

# בדיקה אם יש ערכים חסרים לאחר הניקוי
print("\nMissing values after cleaning:")
print(df.isnull().sum())
df['discount_percentage'] = df['discount_percentage'].str.replace('%', '', regex=True)  # הסרת סימן ה-%
df['rating_count'] = df['rating_count'].str.replace(',', '', regex=True)  # הסרת פסיקים אם יש

# המרת הערכים ל-numeric
df['discount_percentage'] = pd.to_numeric(df['discount_percentage'], errors='coerce')
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
df['rating_count'] = pd.to_numeric(df['rating_count'], errors='coerce')

# הצגת הערכים הייחודיים לאחר הניקוי
print("\nAfter cleaning:")
print(df['discount_percentage'].unique())
print(df['rating'].unique())
print(df['rating_count'].unique())

# הצגת המידע על הנתונים
print("\nData types after cleaning:")
print(df.dtypes)

# בדיקה אם יש ערכים חסרים לאחר הניקוי
print("\nMissing values after cleaning:")
print(df.isnull().sum())
df['rating'] = df['rating'].fillna(df['rating'].mean())
df['rating_count'] = df['rating_count'].fillna(df['rating_count'].mean())
print(df.isnull().sum())
print(df.dtypes)
print(df['rating'].unique())
print(df['rating_count'].unique())
df['rating'] = df['rating'].replace([None, ''], float('nan'))
df['rating_count'] = df['rating_count'].replace([None, ''], float('nan'))
df['rating'] = df['rating'].fillna(df['rating'].mean())
df['rating_count'] = df['rating_count'].fillna(df['rating_count'].mean())
print(df.isnull().sum())
# יצירת Boxplot עבור כל העמודות (כמו 'discounted_price', 'actual_price' ו-'rating_count')
sns.boxplot(x=df['discounted_price'])
plt.show()

sns.boxplot(x=df['actual_price'])
plt.show()

sns.boxplot(x=df['rating_count'])
plt.show()

for column in ['discounted_price', 'actual_price', 'rating_count']:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    df = df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]

# הצגת Boxplot אחרי סינון הערכים הקיצוניים
plt.figure(figsize=(15, 5))
sns.boxplot(data=df[['discounted_price', 'actual_price', 'rating_count']])
plt.show()

# 4. מילוי ערכים חסרים בממוצע בעמודות הנדרשות
df['discounted_price'] = df['discounted_price'].fillna(df['discounted_price'].mean())
df['actual_price'] = df['actual_price'].fillna(df['actual_price'].mean())
df['rating_count'] = df['rating_count'].fillna(df['rating_count'].mean())

# הצגת מספר הערכים החסרים לאחר המילוי
print("\nMissing values after filling:")
print(df.isnull().sum())

# 5. אם יש צורך להחיל את אותה שיטה על עמודות נוספות, חזור על שלבים 4-8 עבור עמודות נוספות
print("\nUnique values in columns after cleaning and transformation:")
print(df['discounted_price'].unique())
print(df['actual_price'].unique())
print(df['rating_count'].unique())

# הצגת סוגי הנתונים אחרי כל תהליך הניקוי
print("\nData types after cleaning and filling:")
print(df.dtypes)

# 6. הצגת תוצאות המידע אחרי ניקוי, הסרה ומילוי
print("\nCleaned DataFrame:")
print(df.head())

# חישוב IQR והסרת ערכים קיצוניים מחדש
def remove_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]

# סינון מחדש של הערכים הקיצוניים בעמודות
df_cleaned = remove_outliers(df, 'discounted_price')
df_cleaned = remove_outliers(df_cleaned, 'actual_price')
df_cleaned = remove_outliers(df_cleaned, 'rating_count')

# הצגת Boxplot אחרי סינון הערכים הקיצוניים
plt.figure(figsize=(15, 5))
sns.boxplot(data=df_cleaned[['discounted_price', 'actual_price', 'rating_count']])
plt.show()

# הצגת מספר הערכים החסרים אחרי הסינון
print(df_cleaned.isnull().sum())

# חישוב IQR והסרת ערכים קיצוניים בעמודות עם גבולות מחמירים יותר (4 * IQR)
def remove_outliers(df, column, factor=4):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - factor * IQR
    upper_bound = Q3 + factor * IQR
    return df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]

# סינון הערכים הקיצוניים בעמודות עם גבולות מחמירים יותר
df_cleaned_aggressive = remove_outliers(df, 'discounted_price', factor=4)
df_cleaned_aggressive = remove_outliers(df_cleaned_aggressive, 'actual_price', factor=4)
df_cleaned_aggressive = remove_outliers(df_cleaned_aggressive, 'rating_count', factor=4)

# הצגת Boxplot אחרי הסינון המחמיר
plt.figure(figsize=(15, 5))
sns.boxplot(data=df_cleaned_aggressive[['discounted_price', 'actual_price', 'rating_count']])
plt.show()

# הצגת מספר הערכים החסרים אחרי הסינון
print(df_cleaned_aggressive.isnull().sum())
# מציאת הערכים הקיצוניים ביותר בעמודות
print("Top 10 Highest values in 'discounted_price':")
print(df['discounted_price'].sort_values(ascending=False).head(10))

print("Top 10 Lowest values in 'discounted_price':")
print(df['discounted_price'].sort_values(ascending=True).head(10))

print("\nTop 10 Highest values in 'rating_count':")
print(df['rating_count'].sort_values(ascending=False).head(10))

print("Top 10 Lowest values in 'rating_count':")
print(df['rating_count'].sort_values(ascending=True).head(10))

df.to_csv('amazon_clean.csv')

