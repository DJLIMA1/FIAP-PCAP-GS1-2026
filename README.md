# Mission Control AI

Projeto feito para a Global Solution 2026.1 da FIAP, na materia de Pensamento
Computacional e Automacao com Python.

## Dados do projeto

Nome da missao: ConnectSat Aurora

Nome da equipe: Equipe ConnectSat

Integrantes:

- Murillo Lima de Carvalho - RM570156
- Augusto de Souza Avila - RM570839

## Ideia do sistema

O programa simula uma central de controle de uma missao espacial. A missao tem
varios ciclos de monitoramento e, em cada ciclo, o codigo analisa:

- temperatura;
- comunicacao;
- bateria;
- oxigenio;
- estabilidade.

Depois disso, o sistema mostra se o ciclo esta normal, em atencao ou critico.
No final tambem aparece um relatorio geral da missao.

## Como os dados foram organizados

Os dados ficam na matriz `dados_missao`. Cada linha e um ciclo da missao.

A ordem dos valores e:

```python
[temperatura, comunicacao, bateria, oxigenio, estabilidade]
```

Exemplo:

```python
[40, 29, 18, 78, 36]
```

## Regras de pontuacao

Cada item analisado recebe uma pontuacao:

- NORMAL: 0 ponto
- ATENCAO: 1 ponto
- CRITICO: 2 pontos

Depois o programa soma os pontos do ciclo:

- 0 a 2 pontos: Status Estavel
- 3 a 5 pontos: Status em Atencao
- 6 a 10 pontos: Status Critico

## Limites usados

- Temperatura: abaixo de 18 ou entre 31 e 35 fica em atencao, acima de 35 fica critico.
- Comunicacao: abaixo de 30 fica critico, de 30 ate 59 fica em atencao.
- Bateria: abaixo de 20 fica critico, de 20 ate 49 fica em atencao.
- Oxigenio: abaixo de 80 fica critico, de 80 ate 89 fica em atencao.
- Estabilidade: abaixo de 40 fica critico, de 40 ate 69 fica em atencao.