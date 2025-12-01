from aptisolve.numerical_aptitude import number_systems
from aptisolve.numerical_aptitude import arithmetic

# Number System Conversion Examples
def demonstrate_number_system():
    print("===== Number System Conversion Examples =====")
    
    # Binary to Decimal conversion with steps
    binary_result = number_systems.convert_number_base(1010, from_base=2, to_base=10)
    print(f"Binary 1010 to Decimal: {binary_result['answer']}")
    print("Steps:")
    for step in binary_result['steps']:
        print(f"  {step}")
    
    # Decimal to Binary conversion with steps
    decimal_result = number_system.convert_base(25, from_base=10, to_base=2)
    print(f"\nDecimal 25 to Binary: {decimal_result['answer']}")
    print("Steps:")
    for step in decimal_result['steps']:
        print(f"  {step}")
    
    # Decimal to Hexadecimal conversion
    hex_result = number_system.convert_base(255, from_base=10, to_base=16)
    print(f"\nDecimal 255 to Hexadecimal: {hex_result['answer']}")
    print("Steps:")
    for step in hex_result['steps']:
        print(f"  {step}")

# LCM and HCF Examples
def demonstrate_lcm_hcf():
    print("\n===== LCM and HCF Examples =====")
    
    # Find LCM and HCF of two numbers
    lcm_hcf_result = number_system.find_lcm_hcf(24, 36)
    print(f"LCM of 24 and 36: {lcm_hcf_result['lcm']}")
    print(f"HCF of 24 and 36: {lcm_hcf_result['hcf']}")
    print("Steps:")
    for step in lcm_hcf_result['steps']:
        print(f"  {step}")
    
    # Find LCM and HCF of multiple numbers
    lcm_hcf_multi = number_system.find_lcm_hcf_multiple([12, 18, 24])
    print(f"\nLCM of 12, 18, and 24: {lcm_hcf_multi['lcm']}")
    print(f"HCF of 12, 18, and 24: {lcm_hcf_multi['hcf']}")
    print("Steps:")
    for step in lcm_hcf_multi['steps']:
        print(f"  {step}")

# Divisibility Check Examples
def demonstrate_divisibility():
    print("\n===== Divisibility Check Examples =====")
    
    # Check if a number is divisible by another
    div_result = number_system.check_divisibility(48, 8)
    print(f"Is 48 divisible by 8? {div_result['result']}")
    print("Steps:")
    for step in div_result['steps']:
        print(f"  {step}")
    
    # Check divisibility rules
    div_rules = number_system.check_divisibility_rules(378)
    print(f"\nDivisibility rules for 378:")
    for divisor, is_divisible in div_rules['results'].items():
        print(f"  Divisible by {divisor}: {is_divisible}")
    print("Steps:")
    for step in div_rules['steps']:
        print(f"  {step}")

if __name__ == "__main__":
    demonstrate_number_system()
    demonstrate_lcm_hcf()
    demonstrate_divisibility()