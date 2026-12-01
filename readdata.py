import pandas as pd
import numpy as np
from bokeh.plotting import figure, show, output_file
from bokeh.models import HoverTool, Span, NumeralTickFormatter, Label


df = pd.read_csv('vehicles.csv')

gas_cars = df[df['Vehicle_Category'] == 'ICE (Gas)']
ev_cars = df[df['Vehicle_Category'] == 'EV']

avg_gas_co2_per_mile = gas_cars['CO2_Emissions_g_per_mile'].mean() / 1000
avg_ev_mpge = ev_cars['Combined_MPG'].mean()

kwh_per_mile = 33.7 / avg_ev_mpge
avg_ev_co2_per_mile = kwh_per_mile * 0.37

print(f"Average Gas Car Tailpipe Emissions: {avg_gas_co2_per_mile:.3f} kg CO2/mile")
print(f"Average EV Grid Emissions: {avg_ev_co2_per_mile:.3f} kg CO2/mile")

gas_manufacturing_kg = 5600   
ev_manufacturing_kg = 8800   

miles = list(range(0, 105000, 5000))
gas_total_co2 = [gas_manufacturing_kg + (avg_gas_co2_per_mile * m) for m in miles]
ev_total_co2 = [ev_manufacturing_kg + (avg_ev_co2_per_mile * m) for m in miles]

breakeven_miles = (ev_manufacturing_kg - gas_manufacturing_kg) / (avg_gas_co2_per_mile - avg_ev_co2_per_mile)
print(f"EV offsets manufacturing carbon debt at: {breakeven_miles:,.0f} miles")

output_file("ev_vs_gas_breakeven.html")

p = figure(
    title="Cumulative Life-Cycle CO2 Emissions: Gas (ICE) vs. Electric (EV)",
    x_axis_label="Miles Driven",
    y_axis_label="Cumulative CO2 Emissions (kg)",
    width=850,
    height=500
)


p.xaxis.formatter = NumeralTickFormatter(format="0,0")
p.yaxis.formatter = NumeralTickFormatter(format="0,0")

p.line(miles, gas_total_co2, legend_label="Gas Vehicle (ICE)", line_width=3, color="#e63946")
p.line(miles, ev_total_co2, legend_label="Electric Vehicle (EV - Avg Grid)", line_width=3, color="#2a9d8f")

breakeven_line = Span(location=breakeven_miles, dimension='height', line_color='#264653', line_dash='dashed', line_width=2)
p.add_layout(breakeven_line)


hover = HoverTool(tooltips=[
    ("Miles Driven", "$x{0,0}"),
    ("Total CO2 (kg)", "$y{0,0}")
])
p.add_tools(hover)

p.legend.location = "top_left"
show(p)


# Fuel Efficiency Comparison
output_file("fuel_efficiency_comparison.html")


avg_ice_combined_mpg = gas_cars['Combined_MPG'].mean()
avg_ev_combined_mpg = ev_cars['Combined_MPG'].mean()

fuel_efficiency_data = pd.DataFrame({
    'Category': ['ICE', 'EV'],
    'Combined_MPG': [avg_ice_combined_mpg, avg_ev_combined_mpg]
})

p4 = figure(
    title="Fuel Efficiency Comparison: ICE vs EV",
    x_axis_label="Vehicle Category",
    y_axis_label="Combined MPG",
    x_range=fuel_efficiency_data['Category'],
    width=850,
    height=500
)

p4.vbar(
    x=fuel_efficiency_data['Category'],
    top=fuel_efficiency_data['Combined_MPG'],
    width=0.5,
    color=["#e63946", "#2a9d8f"]
)

show(p4)