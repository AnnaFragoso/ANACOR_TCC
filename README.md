# 📊 Análise de Experiência do Usuário com Análise de Correspondência (ANACOR)

## 🎯 Objetivo

Este repositório tem como objetivo disponibilizar o código desenvolvido para o cálculo e análise dos resultados do Trabalho de Conclusão de Curso (TCC). 

A aplicação realiza análises estatísticas a partir de dados de um questionário de Experiência do Usuário (UX), utilizando o teste Qui-Quadrado (χ²) para verificar associações entre variáveis categóricas e a Análise de Correspondência (ANACOR) para representação visual dessas relações.

Dessa forma, o projeto permite identificar padrões, relações e tendências nos dados, contribuindo para a interpretação dos resultados e para a validação das hipóteses do estudo.

---

## 🧪 Metodologia de análise

- **Análise de Correspondência (ANACOR)**
- **Teste Qui-Quadrado (χ²)**

---

## ⚙️ Tecnologias utilizadas

- Python 3
- pandas
- matplotlib
- scipy
- prince
- adjustText
- openpyxl

---

## Como executar o projeto

Antes de executar o código, você deve adicionar o arquivo Excel com as respostas do questionário.

📌 Regras importantes:

O arquivo deve estar na mesma pasta do script

⚠️ Caso o nome seja diferente, altere esta linha no código:

df = pd.read_excel("Questionário UX.xlsx")

Instale as dependências:
```bash
pip install pandas matplotlib scipy prince adjustText openpyxl
```

Execute o script:
```bash
python resultados.py
```

Após a execução, será criada automaticamente a pasta:

resultados_analises/

Estrutura gerada:
```bash
resultados_analises/
│
├── analise_1/
│   ├── grafico.png
│
├── analise_2/
│   ├── ...
│
```

## 🔎 Interpretação dos resultados

Qui-Quadrado:

p < 0.05  → Associação significativa
p ≥ 0.05  → Sem associação significativa

Leitura do gráfico ANACOR
Pontos próximos → forte relação
Pontos distantes → pouca relação
Eixos → representam a variância explicada (inércia)

```bash
