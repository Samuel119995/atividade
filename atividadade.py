class Musica:
    def __init__(self, titulo, artista, duracao):
        self.titulo = titulo
        self.artista = artista
        self.duracao = duracao  # em segundos

    def __str__(self):
        minutos = self.duracao // 60
        segundos = self.duracao % 60
        return f"{self.titulo} - {self.artista} ({minutos}:{segundos:02d})"

    def __len__(self):
        return self.duracao

    def __eq__(self, other):
        if not isinstance(other, Musica):
            return False
        return (self.titulo == other.titulo 
                and self.artista == other.artista 
                and self.duracao == other.duracao)

    def __add__(self, other):
        if not isinstance(other, Musica):
            return NotImplemented
        novo_titulo = f"Mashup: {self.titulo} + {other.titulo}"
        novo_artista = f"{self.artista} & {other.artista}"
        nova_duracao = self.duracao + other.duracao
        return Musica(novo_titulo, novo_artista, nova_duracao)
    
m1 = Musica("Song A", "Artista X", 150)
m2 = Musica("Song B", "Artista Y", 200)

print(m1)
print(len(m1))

m3 = m1 + m2
print(m3)

