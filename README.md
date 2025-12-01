# AptiSolve

A comprehensive Python package for solving aptitude problems with detailed step-by-step explanations. Perfect for students preparing for competitive exams, interviews, and aptitude tests.

## Overview

AptiSolve is an educational tool that helps users practice and master various types of aptitude questions commonly found in competitive exams, placement tests, and interviews. Each problem comes with detailed step-by-step solutions, formulas, and practice tips to enhance learning.

## Features

### 📊 Numerical Aptitude
Solve mathematical problems with detailed explanations:
- **Percentages** - Calculate percentages and percentage changes
- **Simple Interest** - Calculate interest and final amounts
- **Compound Interest** - Handle compound interest calculations
- **Profit & Loss** - Determine profit/loss and percentages
- **Time and Work** - Solve work-related problems
- **Time, Speed & Distance** - Calculate distance, speed, and time
- **Ratios & Proportions** - Work with ratios and proportional relationships
- **Averages** - Calculate mean, median, and weighted averages
- **Mixtures & Alligations** - Solve mixture problems
- **Number Systems** - Work with different number systems
- **Permutations & Combinations** - Calculate arrangements and selections
- **Probability** - Solve probability problems

### 🧠 Logical Reasoning
Master logical reasoning with clear explanations:
- **Blood Relations** - Solve family relationship problems
- **Number Series** - Identify patterns in sequences
- **Direction Sense** - Navigate directional problems
- **Coding-Decoding** - Crack coded messages
- **Puzzles** - Solve logical puzzles
- **Syllogisms** - Work with logical statements
- **Statement-Conclusion** - Analyze logical conclusions
- **Analogies** - Find relationships between concepts

### 📈 Data Interpretation
Analyze and interpret data from various formats:
- **Tables** - Analyze tabular data and compare values
- **Graphs** - Interpret line graphs and calculate growth rates
- **Charts** - Analyze pie charts and bar charts

### 📝 Verbal Aptitude
Improve verbal reasoning skills:
- **Reading Comprehension** - Practice passage-based questions
- **Sentence Completion** - Fill in the blanks correctly
- **Grammar & Vocabulary** - Test grammar rules and vocabulary
- **One Word Substitution** - Find single words for phrases
- **Para Jumbles** - Arrange sentences in correct order

## Installation

### Prerequisites
- Python 3.6 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/AptiSolve.git
cd AptiSolve
```

2. Create and activate a virtual environment (recommended):
```bash
# Windows
python -m venv apti
apti\Scripts\activate

# Linux/Mac
python3 -m venv apti
source apti/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install the package in development mode:
```bash
pip install -e .
```


### Interactive Example

Run the interactive example script:

```bash
python example_usage.py
```

This provides a menu-driven interface to practice different types of problems.

## Project Structure

```
AptiSolve/
├── numerical_aptitude/      # Numerical aptitude modules
│   ├── percentages.py
│   ├── simple_interest.py
│   ├── compound_interest.py
│   ├── profit_loss.py
│   └── ...
├── logical_reasoning/       # Logical reasoning modules
│   ├── blood_relations.py
│   ├── number_series.py
│   ├── coding_decoding.py
│   └── ...
├── data_interpretation/     # Data interpretation modules
│   ├── tables.py
│   ├── graphs.py
│   └── charts.py
├── verbalapt/              # Verbal aptitude modules
│   ├── reading_comprehension.py
│   ├── grammar_vocabulary.py
│   ├── sentence_completion.py
│   └── ...
├── tests/                  # Unit tests
├── examples/               # Example scripts
├── data/                   # Question data files
├── main.py                 # CLI entry point
└── setup.py               # Package configuration
```

## Installation

```bash
# Clone the repository
pip install aptisolve
```