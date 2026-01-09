import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import statsmodels.formula.api as smf
import seaborn as sns
df = pd.read_csv('amazon_clean.csv')
print(df.dtypes)
infected_of_discount = df.groupby('discount_percentage')['user_id'].size()
print(infected_of_discount)
plt.hist(infected_of_discount.values,bins = 100)
plt.show()
infected_of_discount.to_csv('infected of discount.csv')
sns.scatterplot(x=df['rating'], y=df['rating_count'])
plt.xlabel('Rating')
plt.ylabel('Sales (Rating Count)')
plt.title('Correlation between Ratings and Sales')
plt.show()

# חישוב הקורלציה בין ביקורות חיוביות לכמות המכירות
correlation = df['rating'].corr(df['rating_count'])
print("Correlation between rating and sales:", correlation)
# סינון מוצרים עם ביקורות חיוביות (דירוג 4.5 ומעלה)
positive_reviews = df[df['rating'] >= 4.5]
negative_reviews = df[df['rating'] <= 4.5]
sns.scatterplot(x=positive_reviews['rating'], y=positive_reviews['rating_count'], color='green', label='Positive Reviews')
sns.scatterplot(x=negative_reviews['rating'], y=negative_reviews['rating_count'], color='red', label='Negative Reviews')
positive_reviews_with_discount = positive_reviews[positive_reviews['discount_percentage'] > 0]
positive_reviews_without_discount = positive_reviews[positive_reviews['discount_percentage'] == 0]
negative_reviews_with_discount = negative_reviews[negative_reviews['discount_percentage'] > 0]
negative_reviews_without_discount = negative_reviews[negative_reviews['discount_percentage'] == 0]
print(positive_reviews_with_discount.isnull().sum())
print(positive_reviews_with_discount['rating_count'].corr(positive_reviews_without_discount['discount_percentage']))
print(negative_reviews_with_discount['rating_count'].corr(negative_reviews_with_discount['discount_percentage']))
negative_reviews_with_discount.to_csv('negative discount.csv')
print(df.dtypes)
corellacia_price_discount = df['discounted_price'].corr(df['discount_percentage'])
print(corellacia_price_discount)


