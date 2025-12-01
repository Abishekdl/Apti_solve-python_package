from aptisolve.data_interpretation import charts
from aptisolve.data_interpretation import tables
from aptisolve.data_interpretation import graphs

# Chart Analysis Examples
def demonstrate_charts():
    print("===== Chart Analysis Examples =====")
    
    # Analyze a pie chart
    pie_data = {
        "labels": ["Category A", "Category B", "Category C", "Category D"],
        "values": [25, 30, 15, 30]
    }
    
    pie_result = charts.analyze_pie_chart(pie_data)
    print("Pie Chart Analysis:")
    print(f"  Total: {pie_result['total']}")
    print(f"  Largest segment: {pie_result['largest_segment']}")
    print(f"  Percentage of Category A: {pie_result['percentages']['Category A']}%")
    print("Steps:")
    for step in pie_result['steps']:
        print(f"  {step}")
    
    # Analyze a bar chart
    bar_data = {
        "categories": ["Jan", "Feb", "Mar", "Apr", "May"],
        "values": [120, 150, 90, 180, 130]
    }
    
    bar_result = charts.analyze_bar_chart(bar_data)
    print("\nBar Chart Analysis:")
    print(f"  Highest value: {bar_result['highest_value']} in {bar_result['highest_category']}")
    print(f"  Average: {bar_result['average']}")
    print("Steps:")
    for step in bar_result['steps']:
        print(f"  {step}")

# Table Analysis Examples
def demonstrate_tables():
    print("\n===== Table Analysis Examples =====")
    
    # Analyze a data table
    table_data = [
        ["Product", "Q1", "Q2", "Q3", "Q4"],
        ["Product A", 100, 120, 140, 110],
        ["Product B", 80, 90, 100, 120],
        ["Product C", 120, 100, 90, 80]
    ]
    
    table_result = tables.analyze_table(table_data)
    print("Table Analysis:")
    print(f"  Row with highest total: {table_result['highest_row']}")
    print(f"  Column with highest total: {table_result['highest_column']}")
    print(f"  Overall total: {table_result['total']}")
    print("Steps:")
    for step in table_result['steps']:
        print(f"  {step}")
    
    # Calculate growth rates
    growth_result = tables.calculate_growth_rates(table_data)
    print("\nGrowth Rate Analysis:")
    for product, rates in growth_result['growth_rates'].items():
        print(f"  {product}: {rates}")
    print("Steps:")
    for step in growth_result['steps']:
        print(f"  {step}")

# Graph Analysis Examples
def demonstrate_graphs():
    print("\n===== Graph Analysis Examples =====")
    
    # Analyze a line graph
    line_data = {
        "x": [2018, 2019, 2020, 2021, 2022],
        "y": [50, 55, 70, 65, 80]
    }
    
    line_result = graphs.analyze_line_graph(line_data)
    print("Line Graph Analysis:")
    print(f"  Trend: {line_result['trend']}")
    print(f"  Growth rate: {line_result['growth_rate']}%")
    print(f"  Highest point: {line_result['highest_point']}")
    print("Steps:")
    for step in line_result['steps']:
        print(f"  {step}")
    
    # Find intersection points
    line_data2 = {
        "line1": {"x": [1, 2, 3, 4, 5], "y": [10, 20, 30, 40, 50]},
        "line2": {"x": [1, 2, 3, 4, 5], "y": [50, 40, 30, 20, 10]}
    }
    
    intersection_result = graphs.find_intersection(line_data2)
    print("\nIntersection Analysis:")
    print(f"  Intersection point: ({intersection_result['x']}, {intersection_result['y']})")
    print("Steps:")
    for step in intersection_result['steps']:
        print(f"  {step}")

if __name__ == "__main__":
    demonstrate_charts()
    demonstrate_tables()
    demonstrate_graphs()