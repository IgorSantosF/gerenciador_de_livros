
class Livro: 
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.lido = False
        
    def marcar_como_lido(self):
        self.lido = True
        
    def exibir_status(self):
        self.status = print(f"Título: {self.titulo}, Autor: {self.autor}, Status: {self.lido}")
        
livro1 = Livro("1984", "George Orwell")
livro2 = Livro("Pai rico e Pai Pobre", "Robert Kiyosaki")

livro1.marcar_como_lido()
livro1.exibir_status()
livro2.exibir_status()


