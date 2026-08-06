from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import sys

#sys.stdout.reconfigure(encoding="utf-8")

# Dataset simples (frases com sentimentos)
frases = [
    "Eu amo aprender IA",
    "Esse filme é maravilhoso",
    "O dia está lindo",
    "Eu odeio esperar",
    "Esse lugar é horrível",
    "Estou muito triste hoje"
]

rotulos = [
    "positivo",
    "positivo",
    "positivo",
    "negativo",
    "negativo",
    "negativo"
]

# Transformando texto em vetores numéricos
vetorizador = CountVectorizer()
X = vetorizador.fit_transform(frases)

# Treinando o modelo
modelo = MultinomialNB()
modelo.fit(X, rotulos)

# Testando o modelo
teste = [
    "estou feliz",
    "não gostei do atendimento"
]

X_teste = vetorizador.transform(teste)
previsoes = modelo.predict(X_teste)

for frase, sentimento in zip(teste, previsoes):
   print(f"{frase} -> {sentimento}")