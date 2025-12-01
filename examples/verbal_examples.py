from aptisolve.verbalapt import reading_comprehension
from aptisolve.verbalapt import utils
from aptisolve.verbalapt import grammar

# Reading Comprehension Examples
def demonstrate_reading_comprehension():
    print("===== Reading Comprehension Examples =====")
    
    # Add a passage
    passage = """
    The Industrial Revolution was a period of major industrialization and innovation 
    that took place during the late 1700s and early 1800s. The Industrial Revolution 
    began in Great Britain and quickly spread throughout the world.
    
    The American Industrial Revolution, commonly referred to as the Second Industrial 
    Revolution, started sometime between 1820 and 1870. This period saw the mechanization 
    of agriculture and textile manufacturing and a revolution in power, including 
    steam ships and railroads, that affected social, cultural, and economic conditions.
    """
    
    reading_comprehension.add_passage("industrial_revolution", passage)
    
    # Get a passage
    retrieved_passage = reading_comprehension.get_passage("industrial_revolution")
    print("Retrieved Passage:")
    print(retrieved_passage[:100] + "...")
    
    # Check an answer
    question = "When did the American Industrial Revolution start?"
    answer = "Between 1820 and 1870"
    
    check_result = reading_comprehension.check_answer("industrial_revolution", question, answer)
    print(f"\nQuestion: {question}")
    print(f"Answer: {answer}")
    print(f"Is correct? {check_result['is_correct']}")
    print("Explanation:")
    print(f"  {check_result['explanation']}")

# Word Utility Examples
def demonstrate_word_utilities():
    print("\n===== Word Utility Examples =====")
    
    # Calculate word similarity
    similarity = utils.calculate_word_similarity("happy", "joyful")
    print(f"Similarity between 'happy' and 'joyful': {similarity}")
    
    # Calculate sentence complexity
    complexity = utils.calculate_sentence_complexity(
        "The quick brown fox jumps over the lazy dog."
    )
    print(f"Complexity of 'The quick brown fox...': {complexity}")
    
    # Get word frequency
    frequency = utils.get_word_frequency("the")
    print(f"Frequency of 'the': {frequency}")
    
    # Find one-word substitution
    substitution = utils.find_one_word_substitution(
        "A person who loves books"
    )
    print(f"One-word substitution for 'A person who loves books': {substitution}")

# Grammar Examples
def demonstrate_grammar():
    print("\n===== Grammar Examples =====")
    
    # Check grammar
    grammar_result = grammar.check_grammar(
        "She don't like apples."
    )
    print(f"Grammar check for 'She don't like apples.':")
    print(f"  Is correct? {grammar_result['is_correct']}")
    print(f"  Correction: {grammar_result['correction']}")
    print("Explanation:")
    print(f"  {grammar_result['explanation']}")
    
    # Identify parts of speech
    pos_result = grammar.identify_parts_of_speech(
        "The quick brown fox jumps over the lazy dog."
    )
    print(f"\nParts of speech:")
    for word, pos in pos_result['parts_of_speech'].items():
        print(f"  {word}: {pos}")

if __name__ == "__main__":
    demonstrate_reading_comprehension()
    demonstrate_word_utilities()
    demonstrate_grammar()