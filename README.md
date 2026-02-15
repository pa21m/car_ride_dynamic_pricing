# Car Ride Dynamic Pricing Strategy (Python)

A dynamic pricing project that:
1) learns a **baseline ride price** from historical data, then  
2) applies **simple demand & supply rules** (with caps/floors) to generate stable, explainable dynamic prices.

## Repo structure

```
.
├── notebooks/
│   └── car_ride_dynamic_pricing_strategy.ipynb
├── data/
│   └── raw/                    # put dynamic_pricing.csv here (git-ignored)
├── src/
│   └── quickcheck.py
├── reports/
│   └── figures/
├── DATA.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Data

Download the dataset from the tutorial link and save it as:

```
data/raw/dynamic_pricing.csv
```

(See `DATA.md`.)

Optional quick check:

```bash
python -m src.quickcheck --data data/raw/dynamic_pricing.csv
```

## Run

Open:

- `notebooks/car_ride_dynamic_pricing_strategy.ipynb`

## Key takeaways (simple)

- The baseline ML model estimates a typical ride price using historical patterns.
- Dynamic pricing adjusts that baseline using demand (riders) and supply (drivers).
- Caps/floors reduce the risk of extreme surges and keep pricing predictable.
- Fairness and stability checks help spot large pricing gaps across categories.

## Business impact

- **Revenue:** higher prices during peak demand / low supply periods.
- **Utilisation:** discounts during quiet periods can help keep drivers busy and attract riders.
- **Trust & control:** guardrails + checks reduce the chance of surprising price spikes.

## Improvements

- Use a **time-based split** (if data has dates) to avoid leakage and better reflect real deployment.
- Add more demand drivers (weather, events, holidays, traffic, promotions).
- Optimise for **profit** (include costs/incentives), not just price.
- Run controlled **A/B tests** on selected routes/segments before scaling.

---

## Credits & References

- **Tutorial reference (includes dataset download link):**  
  https://amanxai.com/2023/06/26/dynamic-pricing-strategy-using-python/
