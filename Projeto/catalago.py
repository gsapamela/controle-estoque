class Produto:
    def __init__(self, nome, setor):
        self.nome  = nome
        self.setor = setor
 
 
class Padaria(Produto):
    def __init__(self, nome):
        super().__init__(nome, setor="Padaria")
 
 
class Bebidas(Produto):
    def __init__(self, nome):
        super().__init__(nome, setor="Bebidas")
 
 
class Rotisseria(Produto):
    def __init__(self, nome):
        super().__init__(nome, setor="Rotisseria")
 
 
produtos = [
    Padaria("Pão"),
    Padaria("Manteiga"),
    Padaria("Maionese"),
    Bebidas("Leite"),
    Bebidas("Refrigerante"),
    Bebidas("Suco"),
    Bebidas("Água"),
    Rotisseria("Mortadela"),
    Rotisseria("Presunto"),
    Rotisseria("Queijo"),   
]
 
catalogo = {str(i): {"nome": p.nome, "setor": p.setor} for i, p in enumerate(produtos, 1)}
