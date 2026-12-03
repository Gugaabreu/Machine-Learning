# Machine Learning com Python

Este repositório reúne atividades, exercícios e exemplos de **Machine Learning** desenvolvidos em Python, utilizando notebooks Jupyter e bibliotecas de análise de dados e aprendizado de máquina.

Os materiais exploram problemas de classificação, regressão, agrupamento, redução de dimensionalidade, seleção de modelos e preparação de dados para treinamento.

## Projetos em Destaque

| Projeto | Tema | Conteúdos principais |
| --- | --- | --- |
| [Atividade 1](Atividade_1/) | Marketing bancário | Classificação de clientes e análise de campanhas de marketing. |
| [Clientes](Clientes/) | Perfil e crédito de clientes | KNN, validação cruzada, SVM, árvores de decisão, Naive Bayes e regressão logística. |
| [Filmes](Filmes/) | Agrupamento de dados | K-Means e identificação de grupos semelhantes. |
| [Housing](Housing/) | Preços de imóveis | Limpeza, pipelines, regressão linear e regularização. |
| [Imóveis](Imoveis/) | Preparação de dados | Normalização, limpeza e exemplos de manipulação de dados imobiliários. |
| [Iris](Iris/) | Classificação | Árvore de decisão aplicada ao conjunto Iris. |
| [Lista de Atividades](Lista_de_Atividades/) | Exercícios diversos | Distâncias, KNN, classificação, modelos, e-mails, clientes e outros problemas de classificação. |
| [MNIST](Mnist/) | Reconhecimento de dígitos | SVM aplicada a imagens de dígitos manuscritos. |
| [NumPy](Numpy/) | Fundamentos numéricos | Exercícios introdutórios de manipulação de dados com NumPy. |
| [Titanic](Titanic/) | Classificação de sobrevivência | Preparação de dados e classificação usando o conjunto Titanic. |

## Conteúdos Abordados

- Limpeza e preparação de dados
- Normalização e transformação de variáveis
- Separação entre treino e teste
- Classificação supervisionada
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- Árvores de decisão
- Naive Bayes
- Regressão logística
- Regressão linear
- K-Means
- Validação cruzada
- Grid Search
- Pipelines de machine learning
- Regularização de modelos
- Métricas e avaliação de resultados

## Organização do Repositório

As pastas estão organizadas de acordo com as bases de dados e os temas das atividades. Os notebooks e as bases utilizadas em cada prática permanecem juntos para facilitar a execução.

```text
.
├── Atividade_1/
├── Clientes/
├── Filmes/
├── Housing/
├── Imoveis/
├── Iris/
├── Lista_de_Atividades/
├── Mnist/
├── Numpy/
└── Titanic/
```

## Bases de Dados

As bases utilizadas nas atividades estão incluídas nas pastas correspondentes, como:

- `bank_marketing_completo.csv`
- `clientes_bruto.csv`
- `clientes_credito.csv`
- `imoveis.csv`
- `imoveis_completo.csv`
- `base_distancias.csv`
- `base_knn_desempenho.csv`
- `classificar_emails.csv`
- `desenvolveu_sepse.csv`
- `modelo_agressivo.csv`
- `modelo_cauteloso.csv`
- `peca_defeituosa.csv`
- `tabela_clientes.csv`

Alguns notebooks utilizam bases carregadas diretamente por URL, como a atividade do Titanic. Nesses casos, é necessário ter acesso à internet no momento da execução.

## Como Executar

É necessário ter Python e Jupyter Notebook ou JupyterLab instalados.

Instale as principais bibliotecas utilizadas:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy jupyter
```

Depois, abra o notebook desejado no Jupyter e execute as células na ordem apresentada. Mantenha cada notebook na pasta em que ele foi disponibilizado, junto das bases utilizadas pela atividade.

## Tecnologias Utilizadas

- **Linguagem:** Python
- **Ambiente:** Jupyter Notebook
- **Manipulação de dados:** pandas e NumPy
- **Visualização:** Matplotlib e Seaborn
- **Machine Learning:** scikit-learn
- **Análise numérica:** SciPy

## Objetivo

Este repositório tem como objetivo organizar os estudos de Machine Learning, registrando exercícios e aplicações de técnicas de classificação, regressão, agrupamento e preparação de dados em Python.

## Autoria

Desenvolvido como parte dos estudos de Machine Learning.
