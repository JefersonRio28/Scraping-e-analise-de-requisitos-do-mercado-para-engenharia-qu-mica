# Scraping-e-analise-de-requisitos-do-mercado-para-engenharia-qu-mica
Pipeline em Python para Web Scraping e NLP de vagas de Engenharia Química no Brasil via Indeed, com análise categorizada de competências e visualização de dados.

# 📊 Chemical Engineering Job Market Analysis (Brazil)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Playwright](https://img.shields.io/badge/Playwright-Automated-green.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458.svg)
![Seaborn](https://img.shields.io/badge/Seaborn-Visualization-3776AB.svg)

Análise de dados do mercado de trabalho para **Engenharia Química no Brasil** através do mapeamento de competências, softwares, metodologias e normas exigidas em vagas do portal **Indeed**.

O projeto utiliza um pipeline automatizado em Python combinando **Web Scraping dinâmico**, **Processamento de Linguagem Natural (NLP)** com expressões regulares e **Visualização de Dados**.

---

## 🎯 Objetivo

Identificar e quantificar a demanda técnica do mercado industrial brasileiro para profissionais da Engenharia Química, categorizando os requisitos das vagas em grupos estratégicos:

- **Simulação & Software:** Aspen Plus, HYSYS, COMSOL, AutoCAD, Python, etc.
- **Engenharia de Processos:** P&ID, Balanço de Massa/Energia, Reatores, Termodinâmica.
- **Segurança & Normas:** HAZOP, NR-13, ISO 9001/14001, PSM.
- **Gestão & Qualidade:** Lean, Six Sigma, 5S, Kaizen.
- **Idiomas Exigidos:** Inglês, Espanhol, Alemão.

---

## 📈 Resultados e Insights

A análise de 42 posições consolidadas no mercado nacional revelou a seguinte distribuição das principais competências técnicas:

| Posição | Competência / Categoria | Frequência (% de Vagas) |
| :---: | :--- | :---: |
| 🥇 1º | **Processos** | **47,3%** |
| 🥈 2º | **Qualidade** | **9,5%** |
| 🥉 3º | **Produção** | **6,8%** |

![Top Competencies](top_skills_positions.png)

---

## 🛠️ Tecnologias e Bibliotecas Utilizadas

- **[Playwright](https://playwright.dev/python/):** Automação de navegação *headless* para suportar a renderização dinâmica em JavaScript e mitigar bloqueios de scraping.
- **[BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/bs4/doc/):** Parsing e estruturação do código HTML.
- **[Pandas](https://pandas.pydata.org/):** Limpeza, manipulação de dataframes, deduplicação e exportação para CSV.
- **[Re (Regular Expressions)](https://docs.python.org/3/library/re.html):** Padrões flexíveis para busca em HTML e mineração de texto (NLP) baseada em limites de palavras (`\b`).
- **[Seaborn](https://seaborn.pydata.org/) & [Matplotlib](https://matplotlib.org/):** Geração do dashboard visual de frequências.

---

## 🏗️ Estrutura do Projeto

```text
├── scraper.py       # Módulo de Web Scraping (Indeed BR + Playwright)
├── processment.py   # Módulo de NLP e categorização do dicionário de competências
├── dashboard.py     # Módulo de geração e exportação do gráfico (Seaborn)
├── ChemEng_positions_br.csv  # Dataset extraído
├── top_skills_positions.png  # Gráfico gerado do Top 10
└── README.md        # Documentação do projeto
