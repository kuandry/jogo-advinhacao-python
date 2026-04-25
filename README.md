# Jogo de Adivinhação em Python

Um jogo simples e interativo em Python para praticar conceitos básicos de programação.

---

## Integrantes do Grupo
- [Douglas da Silva Santos](https://github.com/kuandry)  
- [Fernanda Feitosa Simões Santos](https://github.com/Feehf)  
- [Natam dos Santos Silva](https://github.com/natamdossantos6-gif)  
- [Nicholas Borba Batista](https://github.com/nicholasborba)  
- [Luis Fylipe Lopes da Silva](https://github.com/felphs1003)  


---

## Descrição do Projeto
Este projeto consiste em um jogo interativo desenvolvido em Python que roda diretamente no console.  
O objetivo é que o usuário adivinhe um número secreto gerado aleatoriamente pelo computador entre **1 e 100**.  
O programa fornece feedback imediato no terminal para orientar o jogador até que a resposta correta seja encontrada.

---

## Pré-requisitos
Para rodar este projeto, é necessário ter o **Python 3.x** instalado em sua máquina.  
Para verificar se você já possui o Python instalado, abra o terminal e digite:

```bash
python --version
```
## Pr-requisitos

### Python

Para rodar este projeto, necessário ter o **Python 3.x** instalado em sua máquina, o que estou usando no momento é o **3.14.3**.

 **[Download Python](https://www.python.org/downloads/)**

Para verificar se você já possui o Python instalado, abra o terminal e execute:

```bash
python --version
```

### Extensões Recomendadas (VS Code)

Caso utilize o **Visual Studio Code**, as seguintes extensões são recomendadas para desenvolvimento em Python:

| Extensão | Descrição |
|----------|-----------|
| [Python (Microsoft)](https://marketplace.visualstudio.com/items?itemName=ms-python.python) | Suporte completo linguagem Python (IntelliSense, linting, debugging) |
| [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) | Servidor de linguagem para análise estética e autocompletar avançado |
| [Python Debugger](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy) | Depurador integrado para scripts Python |
| [autopep8](https://marketplace.visualstudio.com/items?itemName=ms-python.autopep8) | Formatação automática de código seguindo o padro PEP 8 |

---

## Como Usar

**1. Clone o repositório:**

```bash
git clone https://github.com/seu-usuario/jogo-advinhacao-python.git
```

**2. Acesse a pasta do projeto:**

```bash
cd jogo-advinhacao-python
```

**3. Execute o arquivo principal:**

```bash
python adivinhacao.py
```

**4.** No terminal, digite seu palpite entre **1 e 100** e siga as instruções exibidas `Muito alto` / `Muito baixo` até acertar o número secreto.

---

## Explicao Técnica

O projeto foi desenvolvido aplicando os seguintes conceitos de lógica de programação dados em sala de aula:

- **Importação de Bibliotecas** Utilizamos `import random` para acessar funções de geração de números aleatórios.

- **Estruturas de Repetição** O uso do `while True` garante que o jogo continue em execuo até que o usuário encontre o número correto.

- **Controle de Fluxo (Condicionais)** Aplicamos `if`, `elif` e `else` para validar o palpite do usuário em relação ao número secreto.

- **Entrada e Saída de Dados** Uso de `input()` para capturar os dados do usuário (convertendo para `int`) e `print()` para exibir o progresso e o resultado final.

- **Variáveis e Acumuladores** A variável `tentativas` incrementada a cada ciclo para exibir o desempenho do jogador ao final da partida.

---

## Demonstração

Exemplo de execução no terminal:

```
Adivinhe o número secreto entre 1 e 100:

Digite seu palpite: 50
 Muito alto! Tente novamente.

Digite seu palpite: 25
 Muito baixo! Tente novamente.

Digite seu palpite: 37
 Parabéns! Você acertou em 3 tentativas.
```

---

## Referências

- [Python Downloads python.org](https://www.python.org/downloads/)
- [Sintaxe básica de escrita e formatação no GitHub GitHub Docs](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
