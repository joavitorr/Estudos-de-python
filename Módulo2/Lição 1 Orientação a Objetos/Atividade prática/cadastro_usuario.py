class cadastro_usuario:
    
    cadastro_usuario = "Cadasto de Usuário"

    def __init__(self, nome, idade, experiencia, nota):
        self.nome = nome
        self.idade = idade
        self.experiencia = experiencia
        self.nota = nota
        
    def classificar(self):

        
        if self.nota >= 7:
            return f"Aprovado"
        elif self.nota >= 5:
            return f"Em análise"
        else:
            return "Reprovado"
        
    def esta_recomendado(self):

        return self.nota > 7

    def __str__(self):
        return f"{self.nome} | {self.idade} | {self.nota} | {self.classificar()}"



# --------- BLOCO PRINCIPAL --------------

usuario_joao = cadastro_usuario("João", 21, 1, 8.5)
usuario_maria = cadastro_usuario("Maria", 25, 3, 6.0)
usuario_pedro = cadastro_usuario("Pedro", 19, 0, 4.0)
usuario_ana = cadastro_usuario("Ana", 28, 5, 7.0)

print(usuario_joao)
print(usuario_maria)
print(usuario_pedro)
print(usuario_ana)
