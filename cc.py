import requests

url = "https://v6.exchangerate-api.com/v6/aaca5166d9abc11da9031b80/latest/EUR"

response = requests.get(url) # get response from request (3 digit code)
rates = response.json() # fetch json file from api
rates = rates["conversion_rates"] # take the concersion_rates segment from the json

if response.status_code != 200:
    print(f"Error: {response.status_code}")
else:
    amount = int(input("Amount: "))
    fromc = input("From currency: ")
    toc = input("To currency: ")
    exch = amount / rates[fromc.upper()] # divide amount by current rate of the currency
    exch = exch * rates[toc.upper()] # multiply above amount by the requested currency rate

    print(f"{amount} {fromc.upper()} is equal to {exch:.2f} {toc.upper()}")

# add gui