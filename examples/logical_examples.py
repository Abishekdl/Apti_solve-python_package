from aptisolve.logical_reasoning import analogy
from aptisolve.logical_reasoning import puzzles
from aptisolve.logical_reasoning import syllogism

# Analogy Examples
def demonstrate_analogy():
    print("===== Analogy Examples =====")
    
    # Solve an analogy with string input
    analogy_result = analogy.solve_analogy("Hand is to Glove as Foot is to", 
                                          ["Sock", "Shoe", "Leg", "Toe"])
    print(f"Hand is to Glove as Foot is to: {analogy_result['answer']}")
    print("Steps:")
    for step in analogy_result['steps']:
        print(f"  {step}")
    
    # Solve an analogy with list input
    analogy_result2 = analogy.solve_analogy(["Book", "Reader"], 
                                           ["Food", "Cook", "Eater", "Recipe"])
    print(f"\nBook is to Reader as Food is to: {analogy_result2['answer']}")
    print("Steps:")
    for step in analogy_result2['steps']:
        print(f"  {step}")

# Puzzle Examples
def demonstrate_puzzles():
    print("\n===== Puzzle Examples =====")
    
    # Solve a seating arrangement puzzle
    clues = [
        "Five friends A, B, C, D, and E are sitting in a row facing north.",
        "A sits at one of the ends.",
        "B sits next to C.",
        "D sits next to E.",
        "C sits in the middle."
    ]
    
    puzzle_result = puzzles.solve_seating_arrangement(clues)
    print("Seating Arrangement Solution:")
    print(f"  Arrangement: {puzzle_result['arrangement']}")
    print("Steps:")
    for step in puzzle_result['steps']:
        print(f"  {step}")
    
    # Solve a blood relation puzzle
    relation_clues = [
        "A is the father of B",
        "C is the mother of B",
        "D is the sister of B",
        "E is the son of A"
    ]
    
    relation_result = puzzles.solve_blood_relation(relation_clues)
    print("\nBlood Relation Solution:")
    print(f"  Relations: {relation_result['relations']}")
    print("Steps:")
    for step in relation_result['steps']:
        print(f"  {step}")

# Syllogism Examples
def demonstrate_syllogism():
    print("\n===== Syllogism Examples =====")
    
    # Solve a syllogism
    premises = [
        "All men are mortal",
        "Socrates is a man"
    ]
    
    conclusion = "Socrates is mortal"
    
    syllogism_result = syllogism.evaluate_syllogism(premises, conclusion)
    print(f"Premises: {', '.join(premises)}")
    print(f"Conclusion: {conclusion}")
    print(f"Is valid? {syllogism_result['is_valid']}")
    print("Steps:")
    for step in syllogism_result['steps']:
        print(f"  {step}")
    
    # Solve another syllogism
    premises2 = [
        "All dogs are animals",
        "Some animals are pets"
    ]
    
    conclusion2 = "Some dogs are pets"
    
    syllogism_result2 = syllogism.evaluate_syllogism(premises2, conclusion2)
    print(f"\nPremises: {', '.join(premises2)}")
    print(f"Conclusion: {conclusion2}")
    print(f"Is valid? {syllogism_result2['is_valid']}")
    print("Steps:")
    for step in syllogism_result2['steps']:
        print(f"  {step}")

if __name__ == "__main__":
    demonstrate_analogy()
    demonstrate_puzzles()
    demonstrate_syllogism()