# Energyy Decode — Current Razorpay Payment Links

These hosted Razorpay Payment Links were supplied by the project owner on 30 December 2026. They are recorded as existing service payment destinations; their current status, amount, expiry, and checkout configuration have not been independently verified.

| Service | Payment Link |
|---|---|
| Astrology | https://rzp.io/rzp/8zOu9Tc2 |
| Vastu | https://rzp.io/rzp/d7k01v1v |
| Numerology | https://rzp.io/rzp/a8f41aq |

## Integration notes

- Treat these as hosted payment destinations, not API credentials.
- Do not infer or hardcode the amount from the URL. Confirm the amount, currency, description, expiry and active status in the Razorpay Dashboard.
- Use the appropriate link only after the customer has selected the corresponding paid service/report.
- Do not treat a browser redirect or user screenshot as verified payment. Confirm payment through Razorpay records or a verified webhook before releasing paid reports.
- For a future integrated checkout, create orders on the backend, verify signatures server-side and handle webhooks idempotently.
- Never commit Razorpay Key Secrets, webhook secrets, access tokens or customer payment data to this repository.
- If a link is replaced, update this document and record the date and reason. Avoid exposing test links in production UI.
