import stripe

# Intentional E2E fixture: legacy Charges API call.
stripe.api_version = "2020-08-27"

def create_charge():
    return stripe.Charge.create(
        amount=2000,
        currency="usd",
        source="tok_visa",
    )
