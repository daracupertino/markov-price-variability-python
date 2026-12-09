
# Price Variability Analysis Using Markov Processes in Python

## Overview

Python implementation of a model based on Markov processes and maximal coupling for analyzing price variability, estimating transition probabilities between discrete states, and analyzing the evolution of probability distributions.

The empirical application considers monthly milk prices paid to producers in Minas Gerais, Brazil, from 2013 to 2025. The computational approach can be adapted to other price series.

## Academic Information

- **Author:** Dara Elice Cunha Marques Cupertino
- **Advisor:** Prof. Willian Vieira de Paula
- **Co-advisor:** Prof. Dr. Alex Sander de Moura
- **Institution:** Federal University of Juiz de Fora (UFJF)
- **Campus:** Governador Valadares
- **Degree:** Bachelor's in Economics
- **Year:** 2026

## Methodology

- Calculation of percentage price changes.
- Discretization into seven states.
- Construction of annual frequency distributions.
- Application of maximal coupling between consecutive annual distributions.
- Aggregation of probability flows between states.
- Estimation of the transition probability matrix.
- Simulation of the evolution of probability distributions.
- Calculation and validation of the stationary distribution using eigenvalues and eigenvectors.

## Repository Structure

| File | Description |
| --- | --- |
| `maximal_coupling_markov_price_variability.py` | Main implementation of the model. |
| `stationary_distribution.py` | Calculation and validation of the stationary distribution. |
| `preco_leite_2013_2025.csv` | Historical monthly milk price dataset. |
| `README.md` | Project documentation. |

## Dependencies

- Python 3
- NumPy
- Pandas
- Matplotlib

## Execution

Install the required libraries:

    pip install numpy pandas matplotlib

Place the Python scripts and CSV file in the same directory.

To execute the main model, run the following command from that directory:

    python maximal_coupling_markov_price_variability.py

To calculate and validate the stationary distribution:

    python stationary_distribution.py

The stationary distribution is determined using eigenvalues and eigenvectors of the transposed transition matrix.

## Data Source

Agrolink — Historical milk prices in Minas Gerais, Brazil.

https://www.agrolink.com.br/cotacoes/historico/mg/leite-1l

The CSV file contains 156 monthly price observations organized into 12 rows representing months and 13 columns representing years, without headers.

## Adaptation to Other Price Series

The model can be adapted to other price series by adjusting:

- The input dataset.
- The reference price preceding the first observation, currently set to BRL 0.98.
- The discretization intervals, when necessary.
- The number of simulation iterations.
- The transition matrix explicitly defined in the stationary distribution script.

---

# Análise da Variabilidade de Preços via Processos Markovianos em Python

## Sobre o projeto

Implementação em Python de um modelo baseado em processos markovianos e acoplamento maximal para análise da variabilidade de preços, estimação das probabilidades de transição entre estados discretos e análise da evolução das distribuições de probabilidade.

A aplicação empírica considera os preços mensais do litro de leite pagos aos produtores em Minas Gerais, no período de 2013 a 2025. A abordagem computacional pode ser adaptada a outras séries de preços.

## Informações acadêmicas

- **Autora:** Dara Elice Cunha Marques Cupertino
- **Orientador:** Prof. Willian Vieira de Paula
- **Coorientador:** Prof. Dr. Alex Sander de Moura
- **Instituição:** Universidade Federal de Juiz de Fora (UFJF)
- **Campus:** Governador Valadares
- **Curso:** Bacharelado em Ciências Econômicas
- **Ano:** 2026

## Metodologia

- Cálculo das variações percentuais dos preços.
- Discretização em sete estados.
- Construção das distribuições anuais de frequência.
- Aplicação do acoplamento maximal entre distribuições anuais consecutivas.
- Agregação dos fluxos de probabilidade entre os estados.
- Estimação da matriz de probabilidades de transição.
- Simulação da evolução das distribuições de probabilidade.
- Cálculo e validação da distribuição estacionária por meio de autovalores e autovetores.

## Estrutura do repositório

| Arquivo | Descrição |
| --- | --- |
| `maximal_coupling_markov_price_variability.py` | Implementação principal do modelo. |
| `stationary_distribution.py` | Cálculo e validação da distribuição estacionária. |
| `preco_leite_2013_2025.csv` | Base de dados históricos mensais do preço do leite. |
| `README.md` | Documentação do projeto. |

## Requisitos computacionais

- Python 3
- NumPy
- Pandas
- Matplotlib

## Execução

Instale as bibliotecas necessárias:

    pip install numpy pandas matplotlib

Mantenha os arquivos Python e CSV no mesmo diretório.

Para executar o modelo principal, utilize o seguinte comando a partir desse diretório:

    python maximal_coupling_markov_price_variability.py

Para calcular e validar a distribuição estacionária:

    python stationary_distribution.py

A distribuição estacionária é determinada por meio dos autovalores e autovetores da matriz de transição transposta.

## Fonte dos dados

Agrolink — Histórico de preços do litro de leite em Minas Gerais.

https://www.agrolink.com.br/cotacoes/historico/mg/leite-1l

O arquivo CSV contém 156 observações mensais de preços, organizadas em 12 linhas correspondentes aos meses e 13 colunas correspondentes aos anos, sem cabeçalhos.

## Adaptação a outras séries de preços

O modelo pode ser adaptado a outras séries de preços mediante o ajuste dos seguintes elementos:

- Base de dados de entrada.
- Preço de referência anterior à primeira observação, atualmente fixado em R$ 0,98.
- Intervalos de discretização, quando necessário.
- Número de iterações da simulação.
- Matriz de transição definida explicitamente no código da distribuição estacionária.

---

## Citation / Citação

CUPERTINO, D. E. C. M. **Análise da variabilidade de preços via processos markovianos em Python.** Monografia (Bacharelado em Ciências Econômicas) — Universidade Federal de Juiz de Fora, Governador Valadares, 2026.

Repository / Repositório:

https://github.com/daracupertino/markov-price-variability-python

---

## License / Licença

The Python source code is licensed under the MIT License.
This license does not extend to third-party data obtained from Agrolink.

Os códigos-fonte em Python estão licenciados sob a licença MIT.
Essa licença não se estende aos dados de terceiros obtidos da Agrolink.
