import click
from numerical_aptitude import (
    percentages, 
    simple_interest, 
    compound_interest, 
    profit_loss,
    number_system,
    permutations_combinations,
    probability
)
from verbalapt import (
    reading_comprehension, 
    sentence_completion,
    grammar_vocabulary,
    one_word_substitution,
    para_jumbles
)
from logical_reasoning import (
    blood_relations,
    number_series,
    direction_sense,
    coding_decoding
)
from data_interpretation import (
    tables,
    graphs,
    charts
)

@click.group()
def cli():
    """Aptitude Master - Numerical and Verbal Aptitude Practice"""
    pass

# Numerical Aptitude Commands
@click.group()
def numerical():
    """Numerical Aptitude Practice"""
    pass

@cli.command()
@click.argument('part', type=float)
@click.argument('whole', type=float)
def percent(part, whole):
    """Calculate percentage of PART relative to WHOLE"""
    result = percentages.calculate_percentage(part, whole)
    click.echo("\nCalculation Steps:")
    for step in result["steps"]:
        click.echo(step)
    click.echo(f"\nFinal Answer: {result['answer']}%")

@cli.command()
@click.argument('principal', type=float)
@click.argument('rate', type=float)
@click.argument('time', type=float)
def si(principal, rate, time):
    """Calculate Simple Interest"""
    result = simple_interest.calculate_simple_interest(principal, rate, time)
    click.echo("\nCalculation Steps:")
    for step in result["steps"]:
        click.echo(step)
    click.echo(f"\nInterest: {result['interest']}")
    click.echo(f"Final Amount: {result['answer']}")

@cli.command()
@click.argument('cost_price', type=float)
@click.argument('selling_price', type=float)
def profit_loss_calc(cost_price, selling_price):
    """Calculate profit or loss and percentage"""
    result = profit_loss.calculate_profit_loss(cost_price, selling_price)
    click.echo("\nCalculation Steps:")
    for step in result["steps"]:
        click.echo(step)
    click.echo(f"\nResult: {result['result']}")
    click.echo(f"Percentage: {result['percentage']}%")

@cli.command()
@click.argument('n', type=int)
@click.argument('r', type=int)
def combination(n, r):
    """Calculate combination (nCr)"""
    result = permutations_combinations.calculate_combination(n, r)
    click.echo("\nCalculation Steps:")
    for step in result["steps"]:
        click.echo(step)
    click.echo(f"\nResult: {result['answer']}")

# Verbal Aptitude Commands
@cli.group()
def verbal():
    """Verbal Aptitude Practice"""
    pass

@verbal.command()
def reading():
    """Practice reading comprehension"""
    # ... existing code ...

# Logical Reasoning Commands
@cli.group()
def logical():
    """Logical Reasoning Practice"""
    pass

@logical.command()
@click.argument('sequence', nargs=-1, type=int)
def series(sequence):
    """Identify pattern in a number series"""
    result = number_series.identify_pattern(list(sequence))
    click.echo("\nPattern Analysis:")
    for step in result["steps"]:
        click.echo(step)
    click.echo(f"\nPattern: {result['pattern']}")
    click.echo(f"Next number: {result['next_number']}")

# Data Interpretation Commands
@cli.group()
def data():
    """Data Interpretation Practice"""
    pass

@data.command()
@click.option('--categories', '-c', multiple=True, help='Categories for pie chart')
@click.option('--values', '-v', multiple=True, type=float, help='Values for pie chart')
def pie_chart(categories, values):
    """Analyze pie chart data"""
    if len(categories) != len(values):
        click.echo("Error: Number of categories must match number of values")
        return
    
    result = charts.find_largest_segment(list(categories), list(values))
    click.echo("\nPie Chart Analysis:")
    click.echo(f"Largest segment: {result['largest_segment']}")
    click.echo(f"Percentage: {result['percentage']}%")

if __name__ == '__main__':
    cli()