"""
Mortgage / Home Loan Calculator — EMI, total interest, and amortization schedule.
Stdlib only. Run: python3 mortgage_calculator.py [--interactive]
"""
import argparse

def emi(principal, annual_rate_pct, years):
    r = annual_rate_pct / 100 / 12
    n = years * 12
    if r == 0: return principal / n
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)

def amortization(principal, annual_rate_pct, years, months=12):
    r = annual_rate_pct / 100 / 12
    monthly = emi(principal, annual_rate_pct, years)
    balance, rows = principal, []
    for m in range(1, months + 1):
        interest = balance * r
        principal_paid = monthly - interest
        balance -= principal_paid
        rows.append((m, monthly, interest, principal_paid, max(0, balance)))
    return monthly, rows

def demo():
    principal, rate, years = 5000000, 8.5, 20
    monthly, rows = amortization(principal, rate, years)
    total_paid = monthly * years * 12
    print("=== Mortgage / Home Loan Calculator ===")
    print(f"Loan: Rs {principal:,} | Rate: {rate}% p.a. | Tenure: {years} years")
    print(f"Monthly EMI: Rs {monthly:,.2f}")
    print(f"Total paid: Rs {total_paid:,.2f} | Total interest: Rs {total_paid-principal:,.2f}")
    print("\nFirst 12 months (amortization):")
    print(f"{'Month':>5} {'EMI':>12} {'Interest':>12} {'Principal':>12} {'Balance':>14}")
    for m, e, i, p, b in rows:
        print(f"{m:>5} {e:>12,.2f} {i:>12,.2f} {p:>12,.2f} {b:>14,.2f}")

def interactive():
    p = float(input("Loan amount (Rs): ")); r = float(input("Annual rate (%): ")); y = int(input("Tenure (years): "))
    monthly, rows = amortization(p, r, y)
    print(f"\nMonthly EMI: Rs {monthly:,.2f} | Total interest: Rs {monthly*y*12-p:,.2f}")
    for m, e, i, pp, b in rows:
        print(f"Month {m}: interest Rs {i:,.2f}, principal Rs {pp:,.2f}, balance Rs {b:,.2f}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--interactive", action="store_true"); a = ap.parse_args()
    interactive() if a.interactive else demo()
