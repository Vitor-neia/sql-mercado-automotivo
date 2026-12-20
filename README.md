# Análise de Negócio com SQL: Mercado Automotivo 🚗

> O que define o preço de um carro usado? Histórico de acidente, número de donos, manutenção ou localização?

Projeto de análise com **SQL** sobre uma base de 5.500 veículos usados. As consultas tratam valores nulos, calculam as métricas de negócio e alimentam dashboards em **Power BI** com medidas em **DAX**.

> **Sobre os dados:** base sintética (fictícia) do Kaggle, usada para praticar SQL e Power BI. Os resultados não representam o mercado real.

## Dashboard

**Precificação e Depreciação**
<img width="1362" height="870" alt="Precificação_Depreciação" src="https://github.com/user-attachments/assets/58f2ea21-e19a-4848-b404-9c9089524fe1" />

**Desempenho e Eficiência**
<img width="1707" height="862" alt="Desempenho_eficiencia" src="https://github.com/user-attachments/assets/deddcebf-5deb-42c0-adba-5067d496b2b1" />

**Risco e Histórico**
<img width="1363" height="865" alt="Risco_Historico" src="https://github.com/user-attachments/assets/edbaf9c9-8039-4e99-b691-2e1aafc2d3fe" />

**Análise de Mercado**
<img width="1370" height="858" alt="Analise_Mercado" src="https://github.com/user-attachments/assets/ea9eb159-e40b-4f6b-b644-736795f16a3c" />

## Perguntas de negócio

1. Carros com histórico de acidente valem menos? Quanto?
2. O número de donos anteriores influencia o preço?
3. Ter histórico de manutenção valoriza o carro?
4. Quais tipos de combustível e carroceria têm mais potência e melhor consumo?
5. Em quais estados estão os carros mais caros?

## Principais insights

- **Acidente derruba o preço:** carros com histórico de acidente valem em média **US$ 6,3 mil**, contra **US$ 16,3 mil** dos que não têm, ou seja, **61% menos**.
- **Cada dono a mais desvaloriza:** o preço médio cai de **US$ 25,0 mil** (1 dono) para US$ 11,1 mil (2), US$ 6,2 mil (3), US$ 3,0 mil (4) e **US$ 1,6 mil** (5 donos).
- **Manutenção pesa pouco:** com manutenção completa, a média é US$ 13,0 mil, contra US$ 11,7 mil sem manutenção (cerca de 11% a mais). O efeito é bem menor que o de acidentes ou de donos.
- **Elétricos são os mais potentes:** média de 299,8 hp, contra cerca de 195 a 197 hp de gasolina, diesel e híbridos.
- **Sedãs e hatches são os mais econômicos:** 38,4 e 37,3 de eficiência média, contra 22,0 das picapes (Truck).
- **Preço por região é parecido:** os estados mais caros (GA, OH e CA) ficam entre US$ 12,8 mil e US$ 13,1 mil em média, uma diferença pequena.

## Exemplo de consulta

```sql
-- Preço médio de carros com e sem histórico de acidente
SELECT Accident_History,
       ROUND(AVG(Selling_Price), 2) AS Avg_Price,
       COUNT(*) AS Qtd_Cars
FROM automobile_dataset
WHERE Accident_History IS NOT NULL
GROUP BY Accident_History;
```

## Tratamento dos dados

- **Valores nulos:** cerca de 15% dos registros não têm `Accident_History` (812), `Service_History` (855), `Fuel_Efficiency` (794) ou `Horsepower` (800). Esses registros são filtrados com `WHERE ... IS NOT NULL` em cada consulta, antes da agregação, para não distorcer as médias.
- **Agregações:** `AVG`, `MAX`, `MIN` e `COUNT` com `GROUP BY`, e `HAVING COUNT(*) >= 10` para ignorar grupos pequenos demais.

## Dados

| Item | Detalhe |
|---|---|
| Origem | Base de veículos usados (`automobile_dataset.csv`) |
| Banco utilizado | SQLite |
| Volume | 5.500 veículos · 10 marcas · 10 estados · anos de 2005 a 2024 |
| Arquivo | `Base_Dados/automobile_dataset.csv` |

**Colunas:** `Make`, `Model`, `Year`, `Fuel_Type`, `Transmission`, `Engine_Size`, `Mileage`, `Horsepower`, `Torque`, `Owners`, `Accident_History`, `Service_History`, `Color`, `Body_Type`, `Drivetrain`, `Fuel_Efficiency`, `Location`, `Selling_Price`.

## Como reproduzir

1. Clone o repositório:
   ```bash
   git clone https://github.com/Vitor-neia/sql-mercado-automotivo.git
   cd sql-mercado-automotivo
   ```
2. Gere o banco SQLite a partir do CSV (o `database.db` não fica no repositório):
   ```bash
   pip install pandas
   python importar.py
   ```
3. Execute os arquivos `.sql` de cada pasta no SQLite (por exemplo, no DB Browser for SQLite).

## Estrutura do repositório

```
├── Base_Dados/                 # base CSV
├── Precificacao_Depreciacao/   # preço por modelo, cor, ano, km e número de donos
├── Risco_Historico/            # acidentes e manutenção
├── Desempenho_Eficiencia/      # potência e consumo
├── Analise_mercado/            # preço e volume por estado
├── .gitignore                  # ignora o database.db gerado localmente
├── importar.py                 # carga do CSV no banco
└── README.md
```

## Tecnologias

- **SQL** (core): agregações, filtros de nulos, `GROUP BY` e `HAVING`
- **Power BI** e **DAX**: 4 painéis (precificação, desempenho, risco e mercado)
- **Python** (Pandas): carga do CSV no SQLite

## Limitações

- As comparações são **descritivas**, sem testes estatísticos.
- Os fatores se misturam: carros com mais donos tendem a ser mais antigos e rodados, então parte da queda de preço por dono pode vir da idade e da quilometragem, e não só do número de donos.
- Os registros com valores nulos foram excluídos de cada análise, não imputados.

**Autor:** Vitor Augusto Neias · [LinkedIn](https://www.linkedin.com/in/vitor-augusto-neias-278a91210/) · [Portfólio](https://vitorneiadata.com.br)
