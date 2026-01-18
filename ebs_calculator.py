# This script calculates various financial metrics for an ecommerce business based on user inputs.
# It includes product costs, sales revenue, marketing expenses, and operational costs to provide a comprehensive financial overview.
# The output includes total revenue, costs, net profit, profit margin, break-even units, ROI, and ROAS.
# The script is designed to help ecommerce entrepreneurs assess their business performance and make informed decisions.

from pyfiglet import Figlet

def get_float_input(prompt):
    """Safely get float input from the user."""
    while True:
        try:
            val = input(prompt)
            return float(val)
        except ValueError:
            print("Invalid input. Please enter a numeric value (e.g., 10 or 10.5).")

def get_int_input(prompt):
    """Safely get integer input from the user."""
    while True:
        try:
            val = input(prompt)
            return int(val)
        except ValueError:
            print("Invalid input. Please enter an integer (e.g., 100).")

def main():
    fig = Figlet(font='doom')
    print(fig.renderText('EBS Calculator'))
    print("Your CLI companion for smart e-commerce decisions.\n")
    print("By: Kenneth Apeh\n")


    # Product & Cost Inputs
    product_name = input("Enter product name: ")
    unit_cost = get_float_input("Unit cost ($): ")
    shipping_cost_per_unit = get_float_input("Shipping cost per unit ($): ")
    platform_fee_percent = get_float_input("Platform fee (% of selling price): ")
    transaction_fee_flat = get_float_input("Flat transaction fee ($): ")
    transaction_fee_percent = get_float_input("Transaction fee (% of selling price): ")
    variable_costs = get_float_input("Other variable cost per unit ($): ")

    # Sales & Revenue Inputs
    selling_price = get_float_input("Selling price ($): ")
    units_sold = get_int_input("Units sold: ")

    # Marketing Inputs
    ad_cost_total = get_float_input("Total ad cost ($): ")

    # Operational Costs
    fixed_costs = get_float_input("Fixed business costs ($): ")

    # Taxes
    tax_rate_percent = get_float_input("Tax rate (%): ")


    # --- Calculations ---

    # Total revenue from sales
    total_revenue = selling_price * units_sold

    # Fees based on selling price (calculated per unit)
    platform_fee_per_unit = (platform_fee_percent / 100) * selling_price
    transaction_fee_per_unit = transaction_fee_flat + (transaction_fee_percent / 100) * selling_price

    # Total cost per unit includes all variable costs
    total_cost_per_unit = (
        unit_cost + shipping_cost_per_unit + platform_fee_per_unit + transaction_fee_per_unit + variable_costs
    )

    # Total cost includes variable costs, fixed costs, and ad costs
    total_cost = (total_cost_per_unit * units_sold) + fixed_costs + ad_cost_total

    # Gross profit calculation (Revenue - Variable costs)
    gross_profit = total_revenue - (total_cost_per_unit * units_sold)

    # Profit before tax
    profit_before_tax = total_revenue - total_cost

    # Calculate tax based on profit before tax (Income Tax)
    tax_amount = max(0, (tax_rate_percent / 100) * profit_before_tax)

    # Net profit is profit before tax minus tax
    net_profit = profit_before_tax - tax_amount

    # Calculate profit margin
    profit_margin = (net_profit / total_revenue) * 100 if total_revenue else 0

    # Break-even analysis (includes fixed costs and ad spend)
    # Break-even = Fixed Costs / Margin per unit
    margin_per_unit = selling_price - total_cost_per_unit
    break_even_units = (
        (fixed_costs + ad_cost_total) / margin_per_unit if margin_per_unit > 0 else float('inf')
    )

    # ROI calculations (Net Profit / Total Investment)
    roi = (net_profit / total_cost) * 100 if total_cost > 0 else 0

    # ROAS (Return on Ad Spend) calculation
    roas = total_revenue / ad_cost_total if ad_cost_total else 0


    # --- Output Summary ---
    print("\nEBS Report:")
    print(f"Product: {product_name}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Cost: ${total_cost:,.2f}")
    print(f"Gross Profit: ${gross_profit:,.2f}")
    print(f"Net Profit (after tax): ${net_profit:,.2f}")
    print(f"Profit Margin: {profit_margin:.2f}%")
    print(f"Break-Even Units: {break_even_units:.2f}")
    print(f"ROI: {roi:.2f}%")
    print(f"ROAS: {roas:.2f}")


if __name__ == "__main__":
    main()
