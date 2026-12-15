import funcoes as func

print("1.1 a)")
print("Exemplo do enunciado")
linhas = func.ler_linhas("exemplo_1.txt")
print(f"Linhas: {linhas}\n")

print("1.1 b)")
corpo = func.extrair_corpo(linhas)
print(f"Corpo: {corpo}\n")

print("1.1 c)")
func.imprimir_informacoes(corpo)

print("1.2)")
print("Exemplos do enunciado")
print(f"Tokenizar exemplo 1: {func.tokenizar("O gato dorme. O cão d'aquella casa não come!")}\n")
print(f"Tokenizar exemplo 2: {func.tokenizar("Olá... tudo bem?")}\n")
print(f"Tokenizar exemplo 3: {func.tokenizar("-- Sim, senhor! [1]")}\n")

print("Aplicando a função ao livro inteiro")
linhas = func.ler_linhas("amor_de_perdicao.txt")
corpo = func.extrair_corpo(linhas)
tokens = func.tokenizar(corpo)

print("\n1.3)")
print("Exemplo do enunciado")
print(f"Frequências: {func.contar_frequencias(["o", "gato", "come", "o", "rato"])}\n")

print("1.4)")
print("Exemplo do enunciado")
top_2 = func.top_n({"o":5, "a":3, "de":4, "que":1} , 2)
print(top_2)

# Imprima as 10 palavras mais frequentes do livro. Que tipo de palavras domina a lista?
frequencias = func.contar_frequencias(tokens)
top_10 = func.top_n(frequencias, 10)
print(f"\nTOP 10 palavras mais frequentes do livro: {top_10}\n")

# Corpus de brincar
corpus = [ "o", "gato", "dorme", ".", "o", "gato", "come", ".", "o", "cão", "dorme", "."]
print("SEÇÃO 2")
print("2.1)")
print("Exemplo do enunciado")
modelo_corpus = func.construir_bigramas(corpus)
print(f"Resultado do modelo de bigramas do corpus: {modelo_corpus}\n")

# Construa o modelo do livro e imprima o dicionário associado a uma palavra à sua escolha
print("Usando o livro")
modelo_livro = func.construir_bigramas(tokens)
print(f"Sucessores de 'mar': {modelo_livro['mar']}\n")

print("2.2)")
print("Exemplos do enunciado")
print(f"Probrabilidade recebe 'o' e 'gato': {func.probabilidade(modelo_corpus, "o", "gato")}")
print(f"Probrabilidade recebe 'o' e 'rato': {func.probabilidade(modelo_corpus, "o", "rato")}\n")

# Calcula no livro a probabilidade de a palavra "o" ser seguida de "mar"
print("Usando o livro")
prob = func.probabilidade(modelo_livro, "o", "mar")
print(f"Probabilidade de 'o' ser seguido de 'mar': {prob}")
print(f"Em porcentagem: {prob * 100:.2f}%\n")

print("2.3)")
sucessores = {"gato": 3, "cão": 1}
contador_gato = 0
for i in range(10000):
    palavra = func.escolher_proxima(sucessores)

    if palavra == "gato":
        contador_gato += 1
print(f"Número de vezes que saiu gato: {contador_gato}\n")

# Gere e imprima 5 frases do livro
print("2.4)")
for i in range(5):
    print(func.gerar_frase(modelo_livro))

print("\n2.5 a)")
print("Exemplos do enunciado")
print(func.formatar(["o", "gato", "dorme", ".", "o", "cão", "come", "!"]))

# Gere um parágrafo com 5 frases a partir do livro
print("\n2.5 b)")
print("Testando com o livro")
paragrafo = func.gerar_texto(modelo_livro, 5)
print(paragrafo)
'''
# As frases são razoáveis localmente (duas palavras seguidas fazem sentido)?
# Sim
# E globalmente?
# Não
# O que é que o modelo não consegue “saber”?
# Se uma frase faz sentido ou não
'''

# Passando o corpus de brincar e 2 conforme o exemplo
print("\n3.1)")
m_2 = func.construir_modelo(corpus, 2)
# Os outros exemplo do projeto
print(f"Tamanho de 'm' no corpus de brincar sendo n=2: {len(m_2)}")
print("Exemplos do enunciado com n=2")
print(f"Primeiro exemplo: {m_2[("o", "gato")]}")
print(f"Segundo exemplo: {m_2[(".", "o")]}\n")

m_1 = func.construir_modelo(corpus, 1)
print(f"Para n = 1: {m_1[("o",)]}")
print(f"Para n = 1: {m_1[(".",)]}\n")

print("3.2)")
for n in (1, 2, 3):
    modelo = func.construir_modelo(corpus, n)
    corretas = 0

    for i in range(100):
        frase = func.gerar(modelo)
        sequencia = ["."] + frase

        valida = True

        for j in range(len(sequencia) - n):
            contexto = tuple(sequencia[j:j+n])
            seguinte = sequencia[j+n]

            if contexto not in modelo:
                valida = False
            elif seguinte not in modelo[contexto]:
                valida = False

        if valida:
            corretas += 1

    print(f"Modelo de ordem {n}: {corretas}/100 frases corretas\n")

print("3.3 a)")
# Construir os quatro modelos e gerar os parágrafos
for n in range(1, 5):
    modelo = func.construir_modelo(tokens, n)
    paragrafo = func.gerar_texto_n(modelo, 5)

    print(f"Modelo de ordem {n}:")
    print(f"{paragrafo}\n")

'''
# (a) O que muda à medida que n aumenta?
# À medida que n aumenta, o texto apresenta maior coerência e as frases ficam mais naturais, isso acontece pois o modelo considera mais palavras anteriores para escolher a seguinte
# Para que valor de n o texto lhe parece melhor?
# n = 4
'''

print("3.3 b)")
# Substituir por uma expressão realmente gerada
expressoes = [
    "ás quatro",                        # n = 1
    "muitas vezes as",                  # n = 2
    "entrar na liteira avoenga",        # n = 3
    "esta boa nova NÃO alegrou simão"   # n = 4
    ]

# Procurar nos tokens do livro
texto_livro = " ".join(tokens)

for expressao in expressoes:
    if expressao in texto_livro:
        print(f"Encontrada: {expressao}")
    else:
        print(f"Não encontrada: {expressao}")

'''
# (b) O modelo está a inventar ou a copiar? Porquê?
# O modelo faz ambos, copia pequenas sequências do livro e combina elas para criar frases novas. Isso acontece porque ele utiliza as palavras e as suas frequências, sem compreender o significado do texto. Quanto maior a ordem do modelo, maior a tendência de reproduzir expressões do original
'''

print("\n4.1 a)")
print("Exemplos do enunciado")
print(f"T = 1: {func.distribuicao_temp({"a": 8, "b": 2}, 1)}")
print(f"T = 0.5: {func.distribuicao_temp({"a": 8, "b": 2}, 0.5)}")
print(f"T = 2: {func.distribuicao_temp({"a": 8, "b": 2}, 2)}")

print("\n4.1 d)")
modelo_2 = func.construir_modelo(tokens, 2)
for T in (0.3, 1, 2):
    print(f"\nTemperatura T = {T}")
    for i in range(3):
        frase = func.formatar(func.gerar_temp(modelo_2, T))
        print(f"{i + 1}. {frase}")

'''
# Descreva a diferença
# À medida que a temperatura aumenta, o modelo torna-se mais aleatório, produzindo escolhas mais variadas, com temperaturas baixas, ele favorece as palavras mais prováveis
# O que acontece quando T → 0?
# Quando T tende para 0, concentra-se nas palavras de maior probabilidade
# E quando T → ∞ ?
# Quando T tende para infinito, as probabilidades dos sucessores aproximam-se de uma distribuição uniforme
'''

print("\n4.2 b)")
n = 3
T = 0.8
texto = func.gerar_texto_final(tokens, n, T)
print(texto)

print("\n4.2 c)")
comentario = (f"\n\nComentário: n = {n}, T = {T}. O texto apresenta alguma coerência local, mas nem sempre mantém um sentido global. A originalidade é limitada pois o modelo utiliza sequências de palavras do livro")
texto_final = texto + comentario
func.guardar_texto(texto_final, "meu_texto.txt")
print(texto_final)