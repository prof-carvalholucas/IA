# Aula 01 — Classificação de Spam (Spam x Ham)

## Objetivo da aula

Neste estudo de caso você vai entender, na prática, como um computador consegue **ler mensagens em português** e **classificar automaticamente** se elas são:

| Classe | Significado | Exemplos |
|--------|-------------|----------|
| `spam` | Mensagem indesejada / suspeita | prêmio falso, golpe, phishing, promoção agressiva |
| `ham` | Mensagem legítima / normal | reunião, aula, trabalho, conversa do dia a dia |

> **Ham** (do inglês) = mensagem “boa”, não-spam.

Você vai:

1. Preparar o ambiente Python
2. Instalar a biblioteca necessária (`scikit-learn`)
3. Executar um modelo simples de classificação
4. Observar as previsões do modelo
5. Experimentar e melhorar o dataset

---

## O que você precisa ter instalado

Antes de começar, confira se o **Python** está instalado.

Abra o terminal (PowerShell ou Prompt de Comando) e digite:

```bash
python --version
```

Se aparecer algo como `Python 3.10` ou superior, está ok.

Se o comando `python` não funcionar, tente:

```bash
py --version
```

---

## Passo a passo — Instalação da biblioteca

Neste exercício usamos a biblioteca **scikit-learn** (no código: `sklearn`).

### Passo 1 — Abrir o terminal na pasta do exercício

```bash
cd C:\Users\SEU_USUARIO\Desktop\IA\aula01\exec01
```

### Passo 2 — (Recomendado) Criar um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente:

**Windows (PowerShell):**

```bash
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bash
.venv\Scripts\activate.bat
```

### Passo 3 — Instalar o scikit-learn

Opção A (direto):

```bash
pip install scikit-learn
```

Opção B (usando o arquivo de dependências):

```bash
pip install -r requirements.txt
```

### Passo 4 — Conferir se instalou corretamente

```bash
python -c "import sklearn; print(sklearn.__version__)"
```

Se aparecer um número de versão, a instalação deu certo.

---

## Passo a passo — Executar o arquivo

O arquivo do estudo de caso é o `main.py`.

```bash
python main.py
```

### Resultado esperado (exemplo)

```text
=== Classificador Spam x Ham ===
Exemplos de treino: 20
Exemplos de teste:  5
--------------------------------------------------
Clique agora e receba mil reais grátis -> spam
Vamos estudar juntos para a prova de amanhã -> ham
Confirme seus dados bancários para liberar o prêmio -> spam
Enviei o material da aula no Drive da turma -> ham
Ganhe um desconto exclusivo abrindo este link -> spam
```

---

# Estudo de Caso — Spam ou não? (Spam x Ham)

## Contexto

Uma escola recebeu reclamações de alunos: a caixa de entrada está cheia de mensagens falsas prometendo prêmios, pedindo senha ou oferecendo “dinheiro fácil”.

A coordenação pediu um **filtro automático** que classifique cada mensagem como `spam` ou `ham`.

## Arquivo de referência

`main.py`

## Conceitos importantes

- **Dataset de treino:** mensagens que o modelo usa para aprender
- **Rótulo:** a resposta correta de cada mensagem (`spam` ou `ham`)
- **Vetorização:** transformar palavras em números (`CountVectorizer`)
- **Modelo:** classificador Naive Bayes (`MultinomialNB`)
- **Previsão:** classificação de mensagens novas que o modelo ainda não viu

## Como o dataset está organizado

No arquivo já existe um **dataset de treino com 20 mensagens**:

- **10 spam** — golpes, prêmios falsos, pedidos de senha, links suspeitos
- **10 ham** — mensagens de trabalho, estudo e conversa normal

Também existem **5 frases de teste** que **não foram usadas no treino**.  
O objetivo é ver se o modelo generaliza (classifica bem frases novas).

### Pistas que o modelo tende a aprender

Palavras e ideias comuns em **spam**:

- ganhe, grátis, prêmio, clique, link, senha, dados bancários, urgente

Palavras e ideias comuns em **ham**:

- reunião, aula, arquivo, trabalho, estudar, obrigado, prazo, equipe

## O que o aluno deve fazer

### Tarefa 1 — Entender o fluxo

Abra `main.py` e identifique:

1. Onde está o **dataset de mensagens**
2. Onde estão os **rótulos** (`spam` / `ham`)
3. Onde o texto vira número (`CountVectorizer`)
4. Onde o modelo é treinado (`MultinomialNB`)
5. Onde o modelo faz previsões (`predict`)

### Tarefa 2 — Executar e observar

1. Execute `python main.py`
2. Anote quantos exemplos de treino e de teste aparecem na saída
3. Para cada frase de teste, anote a previsão (`spam` ou `ham`)
4. Diga se você concorda com cada classificação e por quê

### Tarefa 3 — Experimentar o dataset

Melhore o aprendizado do modelo:

1. Adicione **pelo menos 2 novas mensagens spam** e **2 novas mensagens ham**
2. Inclua os rótulos correspondentes (mantenha a mesma ordem: mensagem ↔ rótulo)
3. Crie **2 frases novas de teste** (uma que pareça spam e outra que pareça ham)
4. Execute de novo e compare se as previsões mudaram

### Tarefa 4 — Caso ambíguo

Teste uma frase “no meio-termo”, por exemplo:

- `"Ganhei um desconto na loja da esquina"`
- `"Clique no link da aula no Classroom"`

Responda:

1. O modelo classificou como `spam` ou `ham`?
2. Na vida real, essa mensagem seria spam? Por quê?
3. O que falta no dataset para o modelo acertar melhor esse tipo de caso?

### Tarefa 5 — Reflexão

1. Por que transformamos texto em vetores numéricos?
2. Por que um dataset maior (20 exemplos) costuma ajudar mais que um dataset muito pequeno?
3. Se o dataset tiver só exemplos de spam e quase nenhum ham, o que pode acontecer nas previsões?
4. O modelo “entende” português de verdade ou apenas encontra padrões estatísticos?

## Critérios de conclusão

Seu exercício estará completo quando:

- [ ] `python main.py` executar sem erro
- [ ] Você entender a diferença entre `spam` e `ham`
- [ ] Você tiver adicionado novas mensagens ao dataset
- [ ] A saída mostrar claramente: `frase -> classificação`
- [ ] Você tiver respondido às reflexões das Tarefas 4 e 5

---

## Resumo rápido dos comandos

```bash
# 1) Entrar na pasta
cd caminho\para\aula01\exec01

# 2) Instalar biblioteca
pip install -r requirements.txt

# 3) Rodar o estudo de caso
python main.py
```

## Dica de encoding (Windows)

Se os acentos saírem errados no terminal, descomente no início do arquivo:

```python
#sys.stdout.reconfigure(encoding="utf-8")
```

tornando:

```python
sys.stdout.reconfigure(encoding="utf-8")
```

Boa prática e bons estudos!
