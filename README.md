# Azul

Interface responsiva do tabuleiro individual do jogo **Azul**, construída com Python (Brython no front-end e Bottle como servidor) e Bulma CSS.


## Como executar

```bash
python -m venv .venv 
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

## Como Jogar (Interação no Tabuleiro)

![Tux, the Linux mascot](./img/tela.png)

Esta interface simula o tabuleiro individual do jogo de tabuleiro *Azul*, permitindo praticar a alocação de azulejos, o revestimento da parede e o controle de pontuação.

1. Escolha o Azulejo
    * Na barra inferior (*Painel de Controle), clique em uma das **5 cores de azulejos* disponíveis (Azul, Amarelo, Vermelho, Preto ou Branco/Turquesa) para selecioná-la.

2. Preencha as Linhas de Padrão (Escadinha)
    * Clique nos espaços da *escadinha* (à esquerda) para posicionar os azulejos da cor selecionada.
    * Clique novamente em uma peça já posicionada caso queira removê-la.
    * Dica de regra: No jogo oficial, cada fileira da escadinha deve conter azulejos de uma única cor.

3. Revestimento da Parede *(Fim da Rodada)
    * Quando uma ou mais fileiras da escadinha estiverem totalmente preenchidas, clique no botão verde *▶️ Revestir Parede*.
    * O sistema moverá automaticamente *1 azulejo* de cada fileira completa para a casa correspondente na *Parede 5x5* (à direita) e esvaziará a fileira da escadinha.
    * Você também pode clicar diretamente em qualquer espaço da Parede 5x5 para encaixar ou remover azulejos manualmente.

4. Linha do Chão (Penalidades)
    * Peças excedentes podem ser colocadas nos *7 arcos inferiores* (-1, -1, -2, -2, -2, -3, -3), que representam os pontos negativos ao final da rodada.

5. Controle de Pontuação e Modos de Visualização
    * *Trilha de Pontuação (Topo):* Clique em qualquer número para mover o marcador preto de pontos.
    * *Alternar Placar (Placar: 1-100 / 1-10):* Alterna entre a trilha oficial completa (0 a 100 pontos) e o modo simplificado (1 a 10).
    * *Completar Mosaico:* Preenche todos os 25 espaços da parede para visualização completa do padrão diagonal.
    * *Resetar:* Limpa o tabuleiro e zera o contador de peças para iniciar uma nova partida.

### Bônus de Fim de Jogo (Referência no Tabuleiro)
* *+2 pontos:* Para cada linha horizontal completa na parede.
* *+7 pontos:* Para cada coluna vertical completa na parede.
* *+10 pontos:* Para cada cor de azulejo que tiver todas as 5 unidades posicionadas na parede.
