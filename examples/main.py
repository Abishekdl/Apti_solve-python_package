
import sys
import os

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    print("=" * 50)
    print("APTISOLVE PACKAGE EXAMPLES")
    print("=" * 50)
    
    print("\nChoose a module to demonstrate:")
    print("1. Numerical Aptitude")
    print("2. Logical Reasoning")
    print("3. Data Interpretation")
    print("4. Verbal Aptitude")
    print("5. Run All Examples")
    
    choice = input("\nEnter your choice (1-5): ")
    
    if choice == '1':
        from aptisolve.numerical_aptitude import number_system
        print("\n=== Number System Examples ===")
        result = number_system.find_lcm_hcf(24, 36)
        print(f"LCM: {result['lcm']}, HCF: {result['hcf']}\nSteps:")
        print('\n'.join(result['steps']))
    
    elif choice == '2':
        from aptisolve.logical_reasoning import analogy
        print("\n=== Logical Reasoning Demo ===")
        
        # Define the analogy question
        analogy_question = "Hand is to Glove as Foot is to ____"
        options = ["Sock", "Shoe", "Leg", "Toe"]
        
        # Display question and options
        print(f"\nQuestion: {analogy_question}")
        for idx, opt in enumerate(options):
            print(f"{chr(65 + idx)}) {opt}")
        
        # Get analysis result
        result = analogy.solve_analogy(analogy_question, options)
        
        # Display analysis
        print(f"\nCorrect Answer: {result['answer']}")
        print("\nSolution Steps:")
        print('\n'.join(result['steps']))
        print(f"\nKey Insight: {result.get('explanation', '')}")
        
    elif choice == '4':
        from aptisolve.verbalapt import grammar_vocabulary
        print("\n=== Grammar Analysis ===")
        result = grammar_vocabulary.check_sentence("She go to school every day.")
        
        print(f"\nOriginal: {result['original']}")
        print(f"Corrected: {result['corrected']}")
        print("\nErrors Found:")
        print('\n'.join([f"- {e}: {r}" for e,r in zip(result['errors'], result['rules'])]))
        print("\nCorrection Steps:")
        print('\n'.join(result['steps']))
    
    elif choice == '3':
        from aptisolve.data_interpretation import charts, tables, graphs
        print("\n=== Data Interpretation Examples ===")
        
        # Complex regional growth analysis table
        table_data = [
            ["Region", "2020", "2021", "2022"],
            ["North", 150, 170, 210],
            ["South", 200, 220, 240],
            ["East", 180, 195, 230],
            ["West", 220, 240, 260]
        ]
        
        analysis_question = "Calculate which region had the highest average annual growth rate (2020-2022)"
        result = tables.analyze_table(table_data, analysis_question)
        
        # Display structured results
        print("\nANALYSIS PROCESS:")
        for step in result['steps']:
            print(f"- {step}")
            
        print(f"\nCONCLUSION: {result['answer']}")
        print(f"Key Tip: {result['practice_tip']}")
        
    elif choice == '4':
        from aptisolve.verbalapt import grammar_vocabulary
        print("\n=== Verbal Aptitude Examples ===")
        result = grammar_vocabulary.check_sentence("She go to school every day.")
        print(f"Grammar Check: {result['corrected_sentence']}")
    
    elif choice == '5':
        print("\nRunning all examples...")
        from aptisolve.numerical_aptitude import number_system
        from aptisolve.logical_reasoning import analogy
        from aptisolve.data_interpretation import charts, tables, graphs
        from aptisolve.verbalapt import grammar_vocabulary
        
        print("\n=== Number System ===")
        result = number_system.find_lcm_hcf(18, 24)
        print(f"LCM: {result['lcm']}, HCF: {result['hcf']}\nSteps:")
        print('\n'.join(result['steps']))
    
        print("\n=== Logical Reasoning ===")
        analogy_result = analogy.solve_analogy("Hot:Cold::Day:?", ["Night", "Light", "Dark"])
        print("Analogy Result:", analogy_result['answer'])
        
        print("\n=== Data Interpretation ===")
        print("Pie Chart Analysis:", charts.analyze_pie_chart(["A", "B"], [30,70], "Largest segment")['answer'])
        print("Sales Table Analysis:", tables.analyze_table([["Sales"], [100]], "Total sales")['answer'])
        
        print("\n=== Verbal Aptitude ===")
        print("Grammar Check:", grammar_vocabulary.check_sentence("I are student")['corrections'])
    
    else:
        print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()