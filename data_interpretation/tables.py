import matplotlib.pyplot as plt

def analyze_table(table_data, question, show_visualization=True):
    """
    Analyze tabular data and answer questions based on it.
    
    Args:
        table_data (list): A 2D list representing the table data
        question (str): The question to be answered based on the table
        show_visualization (bool): Whether to display the visualization
        
    Returns:
        dict: A dictionary containing the answer and steps to solve
    """
    steps = [
        "1. Understand the table structure",
        "2. Identify relevant columns/rows for the question",
        "3. Extract the required data",
        "4. Apply appropriate calculations if needed",
        "5. Formulate the answer"
    ]
    
    # Basic analysis based on the question
    answer = "Placeholder answer based on table analysis"
    
    # Simple analysis for Q3 sales question
    if "Q3" in question and "sales" in question.lower():
        for row in table_data[1:]:
            if row[0] == "A" or row[0] == "Product A":
                q3_index = table_data[0].index("Q3")
                answer = f"Product A's Q3 sales: {row[q3_index]}"
                break
    
    # Complex Growth Rate Analysis
    if "highest average annual growth rate" in question.lower():
        steps = [
            "Identify required metric: Average Annual Growth Rate",
            "Formula: ((Final Year/Initial Year)^(1/Number of Years) - 1) × 100",
            "Calculate for each region:",
        ]
        
        max_growth = 0
        best_region = ""
        
        for row in table_data[1:]:
            try:
                region = row[0]
                initial = float(row[1])  # 2020 value
                final = float(row[3])   # 2022 value
                
                # Compound Annual Growth Rate formula
                years = 2  # 2020 to 2022 = 2 year span
                cagr = ((final/initial) ** (1/years) - 1) * 100
                
                steps.append(f"{region}: ({final}/{initial})^(1/{years}) - 1 = {cagr:.1f}%")
                
                if cagr > max_growth:
                    max_growth = cagr
                    best_region = region
            except:
                continue
        
        if best_region:
            answer = f"{best_region} has the highest CAGR of {max_growth:.1f}%"
            steps.append(f"Conclusion: {answer}")
        else:
            answer = "Unable to calculate growth rates"
            steps.append("Error in growth rate calculations")

    # Add table visualization only if requested
    if show_visualization:
        # Create figure with larger size for better visibility
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.axis('off')
        
        # Create the table properly
        table = ax.table(
            cellText=[row[1:] for row in table_data[1:]], 
            rowLabels=[row[0] for row in table_data[1:]],
            colLabels=table_data[0][1:],
            loc='center',
            cellLoc='center'
        )
        
        # Style the table
        table.auto_set_font_size(False)
        table.set_fontsize(12)
        table.scale(1.2, 1.5)
        
        # Add title with the question
        plt.title(f"Table Analysis: {question}", pad=20, fontsize=14)
        
        # Display the visualization first
        plt.tight_layout()
        plt.show()
        
        # Then display the analysis steps and answer
        print("\n=== ANALYSIS STEPS ===")
        for step in steps:
            print(step)
        
        print(f"\n=== ANSWER ===\n{answer}")
    
    return {
        "answer": answer,
        "steps": steps,
        "practice_tip": "Always read the table headers and understand the units of measurement before analyzing."
    }

def compare_data_points(table_data, categories, metric):
    """
    Compare specific data points across categories in a table.
    
    Args:
        table_data (list): A 2D list representing the table data
        categories (list): List of categories to compare
        metric (str): The metric to compare across categories
        
    Returns:
        dict: A dictionary containing the comparison results and steps
    """
    steps = [
        "1. Identify the categories in the table",
        "2. Locate the metric values for each category",
        "3. Extract the values",
        "4. Compare the values using appropriate method (difference, percentage, ratio)",
        "5. Interpret the comparison results"
    ]
    
    # Placeholder implementation
    comparison_result = "Category A has the highest value for the given metric"
    
    return {
        "result": comparison_result,
        "steps": steps,
        "practice_tip": "When comparing data points, consider both absolute and relative differences."
    }