import requests

def get_exchange_rate(from_currency, to_currency):
    # Use a free API to get exchange rates
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"
    response = requests.get(url)
    
    if response.status_code != 200:
        print("Error fetching exchange rate. Please try again later.")
        return None
    
    data = response.json()
    
    # Extract the rate for the target currency
    rate = data['rates'].get(to_currency)
    if rate is None:
        print("Invalid target currency code.")
        return None
    
    return rate

def convert_currency(amount, rate):
    return amount * rate

print("Currency Converter")

from_currency = input("Enter the currency you have (e.g. USD): ").upper()
to_currency = input("Enter the currency you want (e.g. EUR): ").upper()

try:
    amount = float(input(f"Enter amount in {from_currency}: "))
except ValueError:
    print("Invalid amount entered.")
    exit()

rate = get_exchange_rate(from_currency, to_currency)
if rate:
    converted_amount = convert_currency(amount, rate)
    print(f"{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")
