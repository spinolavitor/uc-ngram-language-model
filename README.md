# 📝 Probabilistic N-gram Language Model & Text Generator

This repository contains a Python implementation of a statistical language model for natural language processing (NLP) and probabilistic text generation. Built from scratch using only the Python standard library, the project explores how word sequences, conditional probabilities, and weighted random sampling can be used to generate text from a literary corpus.

Developed as part of the Computer Engineering curriculum at the University of Coimbra, for the Introduction to Programming and Problem Solving course.

## 🎯 Project Overview

The main goal of this project is to build a configurable language model that learns statistical relationships between tokens in a text corpus and generates new sequences based on those relationships.

The implementation progresses from basic token frequency analysis and bigram models to generalized context-based language models with temperature-controlled sampling. It uses Portuguese literary texts from Project Gutenberg as its source material, with *Amor de Perdição* as the default corpus.

Rather than relying on neural networks or external AI frameworks, the project implements the underlying algorithms directly using Python data structures and probability theory.

## ✨ Features

- **Corpus Preprocessing & Tokenization:**
  - Reads UTF-8 text files and extracts the main body of Project Gutenberg eBooks using their start and end markers when present;
  - Implements a custom tokenizer with lowercase normalization, support for accented characters, internal hyphens and apostrophes, and sentence-ending punctuation;
  - Calculates token frequencies and identifies the most frequent tokens in a corpus.

- **Bigram Language Model:**
  - Constructs a frequency-based transition model from consecutive tokens;
  - Estimates conditional probabilities for observed token transitions;
  - Implements weighted random sampling using cumulative frequencies to select the next token.

- **Generalized N-gram Language Model:**
  - Builds models with configurable context lengths using tuples and nested dictionaries;
  - Generates sentences through next-token sampling and a sliding context window;
  - Supports sentence-ending conditions and configurable maximum generation lengths.

- **Temperature-Controlled Text Generation:**
  - Adjusts successor probability distributions through a configurable temperature parameter;
  - Uses cumulative probability sampling to balance predictable and more varied token choices;
  - Generates and formats sentences and paragraphs, with capitalization and punctuation handling;
  - Exports generated text to a UTF-8 file.

- **Validation & Experimentation:**
  - Includes a script with tokenization examples, probability calculations, and frequency analysis;
  - Uses repeated sampling experiments to inspect the behavior of weighted random selection;
  - Checks generated token transitions against the model and compares different context lengths and temperatures;
  - Uses a fixed random seed (`random.seed(1)`) to support reproducible experiments.

## 🧮 How the Model Works

The model records how often each token follows a given context. The empirical conditional probability of a successor token is obtained by dividing its frequency by the total frequency of all successors of that context.

```math
P(w \mid c) = \frac{\operatorname{count}(c,w)}{\sum_{v}\operatorname{count}(c,v)}
```

During generation, a successor is sampled from this distribution. The oldest token is then removed from the context, and the newly generated token is appended to it. This process repeats until a sentence-ending token is encountered, the maximum token count is reached, or the context has no recorded successors.

Temperature sampling reweights the observed frequencies before normalizing them:

```math
P_T(w \mid c) = \frac{\operatorname{count}(c,w)^{1/T}}{\sum_{v}\operatorname{count}(c,v)^{1/T}}, \qquad T > 0
```

| Temperature | Sampling behavior |
| --- | --- |
| `0 < T < 1` | Favors more frequent successors |
| `T = 1` | Preserves the original empirical distribution |
| `T > 1` | Produces a flatter distribution and more varied choices |

In this implementation, `n` denotes the number of preceding tokens in a context. Under the conventional terminology, a context of length `n` and its successor form an `(n + 1)`-gram.

## 🛠️ Technologies Used

- **Language:** Python 3.12+ (recommended to run the existing experiment script without syntax changes)
- **Standard Library:** `random`
- **Data Structures:** Dictionaries, tuples, and lists
- **Core Concepts:** Natural Language Processing (NLP), statistical language modeling, conditional probability, and weighted random sampling
- **External Dependencies:** None

## 📂 Repository Structure

```text
uc-ngram-language-model/
├── .gitignore              # Rules to ignore caches and generated files
├── README.md               # Project documentation
├── funcoes.py              # Tokenization, model construction, sampling, and text generation
├── testes.py               # Validation and experimentation script
├── exemplo_1.txt           # Small input file for preprocessing examples
├── amor_de_perdicao.txt    # Default Portuguese literary corpus
├── crime_padre_amaro.txt   # Additional Portuguese literary corpus
└── meu_texto.txt           # Generated text output (created at runtime)
```

## 🚀 How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/spinolavitor/uc-ngram-language-model.git
   cd uc-ngram-language-model
   ```

2. Make sure Python 3.12 or newer is available:

   ```bash
   python3 --version
   ```

   No third-party packages need to be installed.

3. Run the validation and experimentation script from the repository root:

   ```bash
   python3 testes.py
   ```

The script prints token statistics, conditional probabilities, sampling experiments, generated sentences, and comparisons between different model configurations. Its final experiment uses a context length of `n = 3` and a temperature of `T = 0.8`, generates ten complete sentences, and saves the text and an accompanying comment to `meu_texto.txt`.

## 💻 Usage Example

The functions in `funcoes.py` can also be imported directly to experiment with different model parameters:

```python
import funcoes as model

lines = model.ler_linhas("amor_de_perdicao.txt")
corpus = model.extrair_corpo(lines)
tokens = model.tokenizar(corpus)

context_length = 3
temperature = 0.8

language_model = model.construir_modelo(tokens, context_length)
generated_tokens = model.gerar_temp(language_model, temperature, max_tokens=40)

print(model.formatar(generated_tokens))
```

To explore the effect of temperature or context length, change the corresponding values and run the example again. Use a positive temperature and a positive context length supported by the corpus.

## 📚 Corpus

The repository uses literary works distributed by Project Gutenberg:

- *Amor de Perdição* by Camilo Castelo Branco (default corpus);
- *O Crime do Padre Amaro* by Eça de Queirós (additional corpus).

The original Project Gutenberg notices are retained in the source files. The experiment script uses the first corpus by default; the second can be loaded explicitly using the same preprocessing functions.

## 📌 Limitations

This is a count-based statistical model, not a neural language model or a large language model (LLM). It does not learn semantic representations or understand the meaning of the text it generates. Increasing context length can improve local consistency, but may also reproduce longer sequences from the training corpus. Unseen contexts are not handled through smoothing or backoff, and global coherence is not guaranteed.

The final ten-sentence generation routine assumes that the supplied corpus and model configuration can produce complete sentences.

## 👥 Authors

- Vítor Spínola Antunes Teles
- Bernardo Simões Sequeira Neto Gomes

Academic project developed at the University of Coimbra.
