from scipy.constants import convert_temperature

def convert(val, from_unit, to_unit):
    """ 
    Temperature units supported by Scipy:
    'C', 'Celsius', 'F', 'Fahrenheit', 'K', 'Kelvin', 'R', 'Rankine'
    """
    
    try: 
      
        result = convert_temperature(val, from_unit, to_unit)
        return round(result, 2)
    except Exception as e:
        return f"Error: {e}"
        
def temp_log_to_file(filename, data):
    with open(filename, "a") as f:
        f.write(data + "\n")
