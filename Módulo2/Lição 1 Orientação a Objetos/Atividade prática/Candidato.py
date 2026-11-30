class Candidato:
    
    nota_minima_aprovacao = 7

    def __init__(self, nome, idade, experiencia, nota):
        self.nome = nome
        self.idade = idade
        self.experiencia = experiencia
        self.nota = nota
        
    def classificar(self):
        
        if self.nota >= self.nota_minima_aprovacao:
            return f"Aprovado"
        elif self.nota >= 5:
            return f"Em análise"
        else:
            return "Reprovado"
        
    def esta_recomendado(self):
        
        return self.nota >= self.nota_minima_aprovacao and self.experiencia >= 2

    def __str__(self):
        return f"Nome: {self.nome} | Idade: {self.idade} | Nota: {self.nota} | Status: {self.classificar()}"

# --------- BLOCO PRINCIPAL --------------

usuario_joao = Candidato("João", 21, 1, 8.5)
usuario_maria = Candidato("Maria", 25, 3, 6.0)
usuario_pedro = Candidato("Pedro", 19, 0, 4.0)
usuario_ana = Candidato("Ana", 28, 5, 7.0)

usuarios = [
    usuario_maria,
    usuario_joao,
    usuario_pedro,
    usuario_ana,
]

total_recomendados = 0

for usuario in usuarios:

    print(usuario)

    if usuario.esta_recomendado():
        print(f"Recomendado: {Candidato.esta_recomendado()}")
        total_recomendados += 1
    else:
        print(f"Recomendado: {Candidato.esta_recomendado()}")