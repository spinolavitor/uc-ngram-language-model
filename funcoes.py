import random

# Para resultados reprodutíveis utilizamos random.seed(1)
random.seed(1)

# 1.1 a)
def ler_linhas(nome_arquivo):
    lista_linhas = []
    with open(nome_arquivo, "r", encoding="utf-8") as ficheiro:
        for linha in ficheiro:
            # right strip() pois o enunciado pede especificamente para remover os caracteres de fim de linha
            linha = linha.rstrip("\n")
            lista_linhas.append(linha)
    # Não é necessário utilizar o close() pois o "with" fecha sozinho o nosso ficheiro
    return lista_linhas

# 1.1 b)
def extrair_corpo(lista_linhas):
    # Inicializando com -1 para representar que ainda não encontramos os marcadores
    inicio = -1
    fim = -1

    for i in range(len(lista_linhas)):
        if lista_linhas[i].startswith("*** START OF"):
            # Guardamos os índices das linhas onde aparecem os marcadores
            inicio = i
        elif lista_linhas[i].startswith("*** END OF"):
            fim = i

    if inicio != -1 and fim != -1 and inicio < fim:
        return lista_linhas[inicio + 1:fim]

    return lista_linhas

# 1.1 c)
def imprimir_informacoes(corpo):
    n_linhas = len(corpo)
    n_caracteres = 0

    for linha in corpo:
        n_caracteres += len(linha)
    
    print(f"Número de linhas: {n_linhas}")
    print(f"Número de caracteres: {n_caracteres}\n")

# 1.2
MEIO = ("-", "'", "’")
FIM = (".", "!", "?")

def tokenizar(texto):
    if isinstance(texto, list):
        texto = " ".join(texto)

    texto = texto.lower()
    tokens = []
    palavra = ""
    i = 0

    while i < len(texto):
        caracter = texto[i]

        if caracter.isalpha():
            palavra += caracter

        elif caracter in MEIO and palavra != "" and i + 1 < len(texto) and texto[i + 1].isalpha():
            palavra += caracter

        else:
            if palavra != "":
                tokens.append(palavra)
                palavra = ""

            if caracter in FIM:
                tokens.append(caracter)

                while i + 1 < len(texto) and texto[i + 1] in FIM:
                    i += 1

        i += 1

    if palavra != "":
        tokens.append(palavra)

    print(f"Número de tokens: {len(tokens)}")

    return tokens

# 1.3
def contar_frequencias(tokens):
    frequencias = {}

    for token in tokens:
        if token in frequencias:
            frequencias[token] += 1
        else:
            frequencias[token] = 1

    return frequencias

# 1.4
def top_n(freqs, n):
    copia = freqs.copy()
    resultado = []

    while len(resultado) < n and len(copia) > 0:
        # list para transformar as chaves do dicionário numa lista
        maior_palavra = list(copia)[0]
        maior_frequencia = copia[maior_palavra]

        for palavra in copia:
            if copia[palavra] > maior_frequencia:
                maior_palavra = palavra
                maior_frequencia = copia[palavra]

        resultado.append((maior_palavra, maior_frequencia))
        del copia[maior_palavra]

    return resultado

# 2.1
def construir_bigramas(tokens):
    modelo = {}

    # -1 pois quando chegamos no último token, não temos uma posição além dele
    for i in range(len(tokens) - 1):
        atual = tokens[i]
        seguinte = tokens[i + 1]

        # Criando o dicionário dos sucessores
        if atual not in modelo:
            modelo[atual] = {}

        # Contando a ocorrência do par atual -> seguinte
        if seguinte not in modelo[atual]:
            modelo[atual][seguinte] = 1
        # Se já existir
        else:
            modelo[atual][seguinte] += 1

    return modelo

# 2.2
def probabilidade(modelo, a, b):
    # A palavra inicial não existe no modelo
    if a not in modelo:
        return 0.0

    # A palavra inicial nunca foi seguida de b
    if b not in modelo[a]:
        return 0.0

    # Somar as contagens de todos os sucessores de a
    total = 0

    for seguinte in modelo[a]:
        total += modelo[a][seguinte]

    return modelo[a][b] / total

# 2.3
def escolher_proxima(sucessores):
    total = 0

    # Soma todas as contagens
    for palavra in sucessores:
        total += sucessores[palavra]

    # Sorteamos um número entre 1 e o total
    r = random.randint(1, total)

    acumulado = 0

    # Procuramos a palavra correspondente ao número sorteado
    for palavra in sucessores:
        acumulado += sucessores[palavra]

        if acumulado >= r:
            return palavra

# 2.4
def gerar_frase(modelo, max_tokens=30):
    frase = []

    # Se não houver sucessores de ".", então não é possível começar
    if "." not in modelo or max_tokens <= 0:
        return frase

    # Escolher a primeira palavra
    atual = escolher_proxima(modelo["."])
    frase.append(atual)

    # Continuar enquanto não houver uma condição de paragem
    while atual not in FIM and len(frase) < max_tokens and atual in modelo:
        atual = escolher_proxima(modelo[atual])
        frase.append(atual)

    return frase
    
# 2.5 a)
def formatar(tokens):
    texto = ""
    inicio_frase = True

    for token in tokens:
        if token in FIM:
            texto += token
            inicio_frase = True

        else:
            if inicio_frase:
                token = token.capitalize()

            if texto != "":
                texto += " "

            texto += token
            inicio_frase = False

    return texto

# 2.5 b)
def gerar_texto(modelo, n_frases):
    frases = []

    for i in range(n_frases):
        tokens = gerar_frase(modelo)
        if tokens != []:
            frase = formatar(tokens)
            frases.append(frase)

    return " ".join(frases)

# 3.1
def construir_modelo(tokens, n):
    modelo = {}

    for i in range(len(tokens) - n):
        # Fatiamento de listas conforme o enunciado sugere
        # Início (inclusivo): i
        # FIm (exclusivo): i + n
        contexto = tuple(tokens[i:i+n])
        seguinte = tokens[i+n]

        # Criamos o dicionário dos sucessores
        if contexto not in modelo:
            modelo[contexto] = {}

        # Contamos as ocorrências
        if seguinte not in modelo[contexto]:
            modelo[contexto][seguinte] = 1
        else:
            modelo[contexto][seguinte] += 1

    return modelo

# 3.2
def gerar(modelo, max_tokens=40):
    contextos = []

    # Encontrar os contextos que começam com "." e não têm outros sinais de FIM
    for contexto in modelo:
        if contexto[0] == ".":
            valido = True

            for token in contexto[1:]:
                if token in FIM:
                    valido = False

            if valido:
                contextos.append(contexto)

    # Caso não existam contextos possíveis
    if len(contextos) == 0 or max_tokens <= 0:
        return []

    # Escolher um contexto inicial ao acaso (agora já é permitido usarar random.choice())
    contexto = random.choice(contextos)

    # Começar com os tokens do contexto, exceto "."
    frase = list(contexto[1:])[:max_tokens]

    # Gerar os tokens seguintes
    while len(frase) < max_tokens and contexto in modelo:
        novo = escolher_proxima(modelo[contexto])
        frase.append(novo)

        # Parar se encontrarmos um sinal de FIM
        if novo in FIM:
            break

        # Deslizar o contexto
        contexto = contexto[1:] + (novo,)

    return frase
    
# 3.3
def gerar_texto_n(modelo, n_frases):
    frases = []

    for i in range(n_frases):
        tokens = gerar(modelo)

        if tokens != []:
            frase = formatar(tokens)
            frases.append(frase)

    return " ".join(frases)
    
# 4.1 a)
def distribuicao_temp(sucessores, T):
    numeradores = {}
    denominador = 0

    # Calculo do numerador e do denominador
    for palavra in sucessores:
        numeradores[palavra] = sucessores[palavra] ** (1/T)
        denominador += numeradores[palavra]

    probabilidades = {}

    # Calculo das probabilidades
    for palavra in numeradores:
        probabilidades[palavra] = numeradores[palavra] / denominador

    return probabilidades

# 4.1 b)
def escolher_proxima_temp(sucessores, T):   
    probabilidades = distribuicao_temp(sucessores, T)

    n = random.random()

    acumulado = 0

    for palavra in probabilidades:
        acumulado += probabilidades[palavra]
        if acumulado >= n:
            return palavra

# 4.1 c)
def gerar_temp(modelo, T, max_tokens = 40):
    contextos = []

    # Encontrar os contextos que começam com "." e não têm outros sinais de FIM
    for contexto in modelo:
        if contexto[0] == ".":
            valido = True

            for token in contexto[1:]:
                if token in FIM:
                    valido = False

            if valido:
                contextos.append(contexto)

    # Se não existirem contextos possíveis
    if len(contextos) == 0 or max_tokens <= 0:
        return []

    # Escolher um contexto inicial ao acaso
    contexto = random.choice(contextos)

    # Começar com os tokens do contexto, exceto "."
    frase = list(contexto[1:])[:max_tokens]

    # Gerar os tokens seguintes
    while len(frase) < max_tokens and contexto in modelo:
        novo = escolher_proxima_temp(modelo[contexto], T)
        frase.append(novo)

        # Parar se encontrarmos um sinal de FIM
        if novo in FIM:
            break

        # Deslizar o contexto
        contexto = contexto[1:] + (novo,)

    return frase
        
# 4.2 a)
def guardar_texto(texto, nome):
    with open(nome, "w", encoding="utf-8") as ficheiro:
        ficheiro.write(texto)

# 4.2 b)
def gerar_texto_final(tokens, n, T):
    modelo = construir_modelo(tokens, n)
    frases = []

    # Gerar 10 frases completas
    while len(frases) < 10:
        frase = gerar_temp(modelo, T)

        if frase != [] and frase[-1] in FIM:
            frases.append(formatar(frase))

    # Juntar as frases
    texto = " ".join(frases)

    # Guardar no ficheiro
    guardar_texto(texto, "meu_texto.txt")

    return texto