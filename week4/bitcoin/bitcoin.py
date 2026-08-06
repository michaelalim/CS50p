import requests
import sys

try:
    amount = float(sys.argv[1])

    response = requests.get(
        "https://rest.coincap.io/v3/assets/bitcoin",
        params={"apiKey": "8d7aa7e4dcf42d0d38ed9932c067d86ecfa6b958fa4df1f31bc2477fc811785c"}
    )
    response.raise_for_status()

    data = response.json()
    converted_amount = float(data["data"]["priceUsd"]) * amount
    print(f"${converted_amount:,.4f}")

except requests.RequestException:
    print("Could not complete request.")
    sys.exit(1)

except TypeError:
    sys.exit(1)

except IndexError:
    print("Missing command-line argument.")
    sys.exit(1)

except ValueError:
    print("Command-line argument is not a number.")
    sys.exit(1)
