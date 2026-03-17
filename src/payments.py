import stripe

stripe.api_key = "sk_test_..."

def create_payment_intent(amount: int, currency: str = "gbp"):
    return stripe.PaymentIntent.create(
        amount=amount,
        currency=currency,
        payment_method_types=["card"]
    )
