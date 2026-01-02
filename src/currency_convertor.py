import requests
from cachetools import cached, TTLCache


# Define the cache with a max size of 100 items and a TTL of 5 minutes (300 seconds)
cache = TTLCache(maxsize=100, ttl=300)


@cached(cache)
def get_exchange_rate(base_currency, target_currency):
    url= f'https://v6.exchangerate-api.com/v6/386517c3df67e8cfa25cc990/latest/{base_currency}'
    response = requests.get(url)
    data = response.json()
    return data['conversion_rates'][target_currency], data['time_last_update_utc'], data['time_next_update_utc']
    

def convert_currency(amount, exchange_rate):
    return amount * exchange_rate


# base_currency = 'USD'
# taget_currency = 'CAD'
# amount = 1


# get_exchange_rate(base_currency, target_currency)


if __name__ == '__main__':
    base_currency = input("Enter base currency: ")
    target_currency = input("Enter target currency: ")
    amount = float(input("Enter amount: "))
    exchange_rate, time_last_update_utc, time_next_update_utc = get_exchange_rate(base_currency, target_currency)
    converted_amount = convert_currency(amount, exchange_rate)
    print(f"{amount} {base_currency} is {converted_amount} {target_currency}")
    print(f"Last Updated: {time_last_update_utc}")
    print(f"Next Update: {time_next_update_utc}")


