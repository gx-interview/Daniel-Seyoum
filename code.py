import pandas as pd
from datetime import timedelta

df = pd.read_csv('source.csv')

df['Datetime'] = pd.to_datetime(df['Datetime'])
df['Datetime'] = df['Datetime'] + timedelta(hours=6)

# Create a mapping of timestamps to ProductA prices for ProductB calculations
product_a_prices = df[df['Name'] == 'ProductA'].set_index('Datetime')['Price'].to_dict()

# Function to calculate total
def calculate_total(row):
    price = row['Price']
    amount = row['Amount']
    purity = row['Purity']
    name = row['Name']
    datetime = row['Datetime']

    if purity == 'Impure':
        price = price * 3 / 4

    if name == 'ProductA':
    # amount * price
        total = amount * price

    elif name == 'ProductB':
    # sub PA price from PB then multiply them
        product_a_price = product_a_prices[datetime]

        if purity == 'Impure':
            product_a_price = product_a_price * 3 / 4 # adjust A too

        diff = price - product_a_price
        total = amount * diff
    else:
        total = 0

    return total

df['total'] = df.apply(calculate_total, axis=1)
df['total'] = df['total'].round(2) #rounded here to match source.csv rounding
df.to_csv('result.csv', index=False)
