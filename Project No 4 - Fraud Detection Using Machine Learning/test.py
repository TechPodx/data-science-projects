class pizza:
    def __init__(self, name, crust, size):
        self.name = name
        self.crust = crust
        self.size = size
        
    def pizza_base(self, g_flour, g_sause, g_salt):    
        total_grams = g_flour + g_sause + g_salt
        return total_grams
        
        

class kebab:
    def __init__(self, name, type, size):
        self.name = name
        self.type = type
        self.size = size

class kebabPizza(pizza):
    def __init__(self, sauace, cheese):
        self.sauace = sauace
        self.cheese = cheese
    
    
        
        


new_kebab_pizza = kebabPizza("Tomato", "Mozerella")




print(new_kebab_pizza.pizza_base(100, 5, 2))
        


