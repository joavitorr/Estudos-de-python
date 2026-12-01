
class Candidato:
    
    nota_minima_aprovacao = 7

    def __init__(self, nome, idade, experiencia, nota):
        self.nome = nome
        self.idade = idade
        self.experiencia = experiencia
        self.nota = nota
        
    def classificar(self):
        
        if self.nota >= Candidato.nota_minima_aprovacao:
            return "Aprovado"
        elif self.nota >= 5 and self.nota < Candidato.nota_minima_aprovacao: #A nota miníma para análise, está relacionado à nota miníma para ser aprovado
            return "Em análise"
        else:
            return "Reprovado"
        
    def esta_recomendado(self):
        
        return self.nota >= Candidato.nota_minima_aprovacao and self.experiencia >= 2

    def __str__(self):
        return f"Nome: {self.nome} | Idade: {self.idade} | Nota: {self.nota} | Status: {self.classificar()}"

# --------- BLOCO PRINCIPAL --------------



candidato_joao = Candidato("João", 21, 1, 8.5)
candidato_maria = Candidato("Maria", 25, 3, 6.0)
candidato_pedro = Candidato("Pedro", 19, 0, 4.0)
candidato_ana = Candidato("Ana", 28, 2, 7.0)

candidatos = [
    candidato_maria,
    candidato_joao,
    candidato_pedro,
    candidato_ana,
]
# ---------- EXECUÇÃO DO PROGRAMA ----------

total_recomendados = 0

for candidato in candidatos:

    print(candidato)

    recomendado = candidato.esta_recomendado()
    print(f"Recomendado: {recomendado}")

    if recomendado:
        total_recomendados += 1

# ---------- RESULTADO FINAL ----------

print("\n" + "-" * 50)
print(f"Total de recomendados obtido: {total_recomendados}")

# Comparação entre previsão e resultado
total_recomendados_previsto = 1

if total_recomendados_previsto != total_recomendados:
    print("DIVERGÊNCIA! O total previsto é diferente do obtido.")
else:
    print("Previsão confirmada! Os totais são iguais.")

print("-" * 50)
