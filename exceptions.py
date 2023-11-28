class ErreurDate(RuntimeError):
    
    def __init__(self, message):
        self.message = RuntimeError("la date specifiee est superieure a la date du jour")
   
    def __str__(self):
        return f'{self.message}'
    
class ErreurQuantité(RuntimeError):
    
    def __init__(self, message):
        self.message = RuntimeError("quantite incorrecte")
   
    def __str__(self):
        return f'{self.message}'
    
class LiquiditéInsuffisante(RuntimeError):
    
    def __init__(self, message):
        self.message = RuntimeError("liquidite insuffisante")
   
    def __str__(self):
        return f'{self.message}'
    