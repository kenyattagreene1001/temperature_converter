import temp_logic  

def main():
    print("--- Scientific Temperature Converter ---")
    use_log = input("Would you like to log results to a file? (y/n): ").lower() == 'y'
    log_file = "temp_conversion_log.txt"
    
   
    symbols = {"C": "°C", "F": "°F", "K": "K", "R": "R"}
    
    menu = {
        "1": ("C", "K"), "2": ("C", "R"), "3": ("C", "F"),
        "4": ("F", "C"), "5": ("F", "K"), "6": ("F", "R"),
        "7": ("R", "F"), "8": ("R", "C"), "9": ("R", "K"),
        "10": ("K", "C"), "11": ("K", "R"), "12": ("K", "F"),
    }
    
    while True:
        print("\nOptions:")
        print("1: Celsius (°C) to Kelvin (K) | 2: Celsius (°C) to Rankine (R) | 3: Celsius (°C) to Fahrenheit (°F)")
        print("4: Fahrenheit (°F) to Celsius (°C) | 5: Fahrenheit (°F) to Kelvin (K) | 6: Fahrenheit (°F) to Rankine (R)")
        print("7: Rankine (R) to Fahrenheit (°F) | 8: Rankine (R) to Celsius (°C) | 9: Rankine (R) to Kelvin (K)")
        print("10: Kelvin (K) to Celsius (°C) | 11: Kelvin (K) to Rankine (R) | 12: Kelvin (K) to Fahrenheit (°F)")
        print("Q: Exit")
        
        choice = input("\nSelect an option: ").upper()
        
        if choice == 'Q':
            print("Exiting...")
            print("Goodbye!")
            break
            
        if choice in menu:
            from_u, to_u = menu[choice]
           
            disp_from = symbols[from_u]
            disp_to = symbols[to_u]
            
            try:
                val = float(input(f"Enter temperature in {disp_from}: "))
                result = temp_logic.convert(val, from_u, to_u)
                
                output = f"{val}{disp_from} is {result}{disp_to}"
                print(f"\n>>> {output}")
                
                if use_log:
                    temp_logic.temp_log_to_file(log_file, output)
            except ValueError:
                print("Invalid input. Please enter a number.")
        else:
            print("Invalid selection.")
            
if __name__ == "__main__":
    main()
