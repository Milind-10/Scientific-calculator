import math

Allowed_functions = {
    "sin" :math.sin,
    "cos" : math.cos,
    "tan" : math.tan,
    "asin" : math.asin,
    "acos" : math.acos,
    "atan" : math.atan,
    "log" : math.log,
    "log10" : math.log10,
    "exp" : math.exp,
    "sqrt" : math.sqrt,
    "pi" : math.pi,
    "e" : math.e,
    "pow" : math.pow,
    "factorial" : math.factorial,
    "degrees" : math.degrees,
    "radians" : math.radians
}


def evaluate_expression(expression: str) -> str:
 
    

    try:
        result = eval(expression, {"_builtins_":{}}, Allowed_functions)

        return str(round(result,10))
    
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except (SyntaxError, NameError, TypeError):
        return "Invalid Input"
    except Exception as e:
        return f"Error : {str(e)}"
    




