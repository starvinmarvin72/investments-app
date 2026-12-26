import flet as ft

def potential_interest_earned(monthly_deposits: float, annual_growth: float, number_of_years: int) -> float:
    balance = 0
    monthly_rate = annual_growth / 12
    for index in range(number_of_years * 12):
        balance = balance * (1 + monthly_rate)
        balance = balance + monthly_deposits
    return balance

def main(page: ft.Page):
    page.title = "Investments and Interest App"
    page.add(ft.Text("Estimate what your monthly deposits could grow to over time with compound interest!"))
    page.add(ft.Text("Enter your monthly deposits, expected annual growth rate, and number of years to see the potential interest earned."))
    page.add(ft.Text("The result will show the estimated balance including the interest earned over time."))
    page.add(ft.Text("Try adjusting the values to see how different deposit amounts, growth rates, and time periods affect your potential earnings."))
    page.add(ft.Text("Note: This is an estimate and actual results may vary based on market conditions and other factors."))
    page.add(ft.Text("Happy investing!"))
    monthly_box = ft.TextField(label="Monthly Deposits (exact amount, e.g., 100.00)")
    annual_growth_box = ft.TextField(label="Annual Growth Rate (as a decimal, e.g., 0.05 for 5%)")
    number_of_years_box = ft.TextField(label="Number of Years")
    results_text = ft.Text("Estimated Balance", size=20)
    page.add(monthly_box, annual_growth_box, number_of_years_box, results_text)
    def calc_clicked(e):

        if not monthly_box.value or not annual_growth_box.value or not number_of_years_box.value:
            results_text.value = "Please, fill in all three boxes :)"
            page.update()
            return
        try:

            monthly_deposits = float(monthly_box.value)
            annual_growth = float(annual_growth_box.value)
            year_of_growth = int(number_of_years_box.value)
        except ValueError:
            results_text.value = "Please, enter numbers only :)"
            page.update()
            return
        estimated_balance = potential_interest_earned(monthly_deposits, annual_growth, year_of_growth)
        results_text.value = f"Estimated Balance = ${estimated_balance:,.2f}"
        page.update()
    page.add(ft.Button("Calculate", on_click=calc_clicked))
ft.run(main)
