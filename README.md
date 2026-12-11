# Crédito às famílias no Brasil: onde investigar o risco antes de mudar limites?

Case independente de **Business Analytics**. Usei dados públicos para transformar um alerta de mercado em uma pergunta que um banco pode testar com dados da própria carteira.

> **Em outubro de 2026, o atraso acima de 90 dias atingiu 10,08% da carteira de cartão no mercado brasileiro, ante 8,20% no conjunto do crédito livre às pessoas físicas.**

![Série mensal de inadimplência acima de 90 dias no cartão e no crédito livre a pessoas físicas, de outubro de 2024 a outubro de 2026.](graficos/atraso.svg)

O cartão faz parte do total de crédito livre PF. A comparação é entre uma modalidade e o agregado que a contém, não entre dois grupos independentes.

## O que mudou em 12 meses?

| Indicador | Out/2025 | Out/2026 | Variação |
|---|---:|---:|---:|
| Atraso acima de 90 dias no cartão | 8,66% | 10,08% | +1,42 p.p. |
| Atraso acima de 90 dias no crédito livre PF | 6,86% | 8,20% | +1,34 p.p. |
| Novas concessões de crédito livre PF | R$ 344,99 bi | R$ 347,01 bi | +0,59% nominal |
| Spread médio de novas operações de crédito livre PF | 45,24 p.p. | 49,16 p.p. | +3,92 p.p. |

![Concessões nominais e spread do crédito livre a pessoas físicas, em painéis com unidades e escalas separadas.](graficos/concessoes-spread.svg)

O [Focus de 4 de dezembro de 2026](https://www.bcb.gov.br/content/focus/focus/R20261204.pdf#page=1) colocava a mediana da Selic ao fim de 2027 em **13,00% a.a.**, com **IPCA de 5,32%** e **crescimento do PIB de 0,71%**. Esse cenário justifica testar a exposição a juros altos por mais tempo. Não prova que a Selic causou a alta da inadimplência.

## A decisão que a análise sustenta

Antes de propor uma alteração geral de limite ou preço, eu compararia **safras de cartão no mesmo tempo de carteira**, separando por canal de aquisição e faixa de risco. Acompanhar atraso superior a 90 dias, perdas de crédito e margem após perdas ajuda a identificar onde vale investigar ou testar uma intervenção. As safras mais recentes precisam maturar antes dessa comparação. O case não usa dados de um banco nem atesta o resultado de uma intervenção.

## Dados e método

- **Grão:** mês de referência no Brasil, de out/2024 a out/2026; 25 meses completos.
- **Fontes:** [SGS / Banco Central](https://www.bcb.gov.br/estatisticas/estatisticasmonetariascredito) e [nota de 27/11/2026](https://www.bcb.gov.br/content/estatisticas/hist_estatisticasmonetariascredito/202611_Texto_de_estatisticas_monetarias_e_de_credito.pdf).
- **Códigos SGS:** 20662 (concessões em R$ milhões, convertidas para bilhões), 20740 (juros das novas operações em % a.a.), 20809 (spread em p.p.), 21112 (inadimplência do crédito livre PF) e 21129 (inadimplência do cartão total). A inadimplência é o percentual da carteira com pelo menos uma parcela em atraso superior a 90 dias.
- **Cuidados:** concessões são fluxo nominal e não foram ajustadas pela sazonalidade; juros e spread referem-se às novas operações, enquanto inadimplência se refere ao saldo da carteira. Comparei o mesmo mês de anos diferentes para reduzir a influência da sazonalidade, sem tratá-la como eliminada.
- **Validação:** uma linha por mês, sem lacunas; três competências confrontadas com a saída de trabalho (out/2025, set/2026 e out/2026). Os juros de set/2026 e out/2026 também conferem com a precisão da nota do BCB.

## Replicar os gráficos

Os dados públicos usados estão em [`dados/credito_pf.csv`](dados/credito_pf.csv). A leitura executiva foi montada no Looker Studio; esta versão inclui gráficos estáticos que não exigem login ou acesso ao painel original. Para gerar os SVGs com a mesma base congelada, execute `python scripts/plotar.py` a partir da raiz do repositório. O script usa somente a biblioteca padrão, lê o CSV e escreve apenas em `graficos/`.
