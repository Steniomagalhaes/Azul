from browser import document, html

TIPOS_AZULEJO = [
    ("tile-azul", "◆"),
    ("tile-amarelo", "❖"),
    ("tile-vermelho", "◆"),
    ("tile-preto", "❁"),
    ("tile-branco", "✴"),
]

PENALIDADES = ["-1", "-1", "-2", "-2", "-2", "-3", "-3"]


class TabuleiroAzul:

  def __init__(self, container_id):
    self.container = document[container_id]
    self.pecas_ativas = 0
    self.azulejo_atual = 0
    self.placar_completo = True
    self.pattern_rows = []
    self.wall_matrix = []
    self.score_slots = []
    self.botoes_paleta = []
    self.montar_paleta()
    self.desenhar()

  def montar_paleta(self):
    paleta = document["paleta-cores"]
    paleta.clear()
    self.botoes_paleta = []

    for idx, (classe_cor, icone) in enumerate(TIPOS_AZULEJO):
      classes = f"palette-btn {classe_cor} azulejo-colocado"
      if idx == self.azulejo_atual:
        classes += " ativo"
      btn = html.BUTTON(icone, Class=classes, type="button")
      btn.bind("click", lambda ev, i=idx: self.selecionar_cor_paleta(i))
      self.botoes_paleta.append(btn)
      paleta <= btn

  def selecionar_cor_paleta(self, indice):
    self.azulejo_atual = indice
    for i, btn in enumerate(self.botoes_paleta):
      if i == indice:
        btn.classList.add("ativo")
      else:
        btn.classList.remove("ativo")

  def desenhar(self):
    self.container.clear()
    self.pecas_ativas = 0
    self.pattern_rows = []
    self.wall_matrix = []
    self.score_slots = []
    self.atualizar_contador()

    board = html.DIV(Class="board-container")

    # 1. Trilha de Pontuação
    score_track = html.DIV(Class="score-track")
    if self.placar_completo:
      zero_row = html.DIV(Class="score-zero-row")
      btn_zero = html.BUTTON(
          "0",
          Class="score-slot destaque-5 ativo",
          style={"width": "42px"},
          type="button",
      )
      btn_zero.bind("click", self.marcar_ponto)
      self.score_slots.append(btn_zero)
      zero_row <= btn_zero
      score_track <= zero_row

      grid = html.DIV(Class="score-grid-20")
      for i in range(1, 101):
        cls = "score-slot destaque-5" if i % 5 == 0 else "score-slot"
        txt = str(i) if i % 5 == 0 else ""
        btn = html.BUTTON(txt, Class=cls, title=f"{i} pontos", type="button")
        btn.bind("click", self.marcar_ponto)
        self.score_slots.append(btn)
        grid <= btn
      score_track <= grid
    else:
      grid = html.DIV(Class="score-grid-10")
      for i in range(1, 11):
        cls = "score-slot destaque-5" if i % 5 == 0 else "score-slot"
        if i == 1:
          cls += " ativo"
        btn = html.BUTTON(str(i), Class=cls, type="button")
        btn.bind("click", self.marcar_ponto)
        self.score_slots.append(btn)
        grid <= btn
      score_track <= grid

    board <= score_track

    # 2. Área Central (Escadinha + Setas + Parede 5x5)
    middle = html.DIV(Class="middle-area")

    left_wrap = html.DIV(Class="left-pattern-wrapper")
    left_wrap <= html.DIV("❖ AZUL ❖", Class="board-emblem")

    pattern_lines = html.DIV(Class="pattern-lines")
    for row in range(1, 6):
      row_div = html.DIV(Class="pattern-row")
      row_slots = []
      for col in range(1, row + 1):
        slot = html.BUTTON(Class="pattern-slot", type="button")
        slot.bind("click", self.clicar_escadinha_ou_chao)
        row_slots.append(slot)
        row_div <= slot
      self.pattern_rows.append(row_slots)
      pattern_lines <= row_div

    left_wrap <= pattern_lines
    middle <= left_wrap

    arrows = html.DIV(Class="arrows-col")
    for _ in range(5):
      arrows <= html.DIV("▶", Class="arrow-icon")
    middle <= arrows

    wall_grid = html.DIV(Class="wall-grid")
    for row in range(5):
      wall_row = []
      for col in range(5):
        tipo_idx = (col - row) % 5
        classe_cor, icone = TIPOS_AZULEJO[tipo_idx]
        slot = html.BUTTON(icone, Class=f"wall-slot {classe_cor}", type="button")
        slot.attrs["data-cor"] = classe_cor
        slot.bind("click", self.clicar_parede)
        wall_row.append(slot)
        wall_grid <= slot
      self.wall_matrix.append(wall_row)
    middle <= wall_grid

    board <= middle

    # 3. Rodapé (Penalidades + Bônus)
    bottom = html.DIV(Class="bottom-area")

    floor_track = html.DIV(Class="floor-track")
    for pen in PENALIDADES:
      item = html.DIV(Class="floor-item")
      item <= html.SPAN(pen, Class="penalty-badge")
      slot = html.BUTTON(Class="floor-slot", type="button")
      slot.bind("click", self.clicar_escadinha_ou_chao)
      item <= slot
      floor_track <= item
    bottom <= floor_track

    bonus_box = html.DIV(Class="bonus-legend")

    b_horiz = html.DIV(Class="bonus-item")
    b_horiz <= html.SPAN("━━━", style={"letterSpacing": "-2px"})
    b_horiz <= html.SPAN("+2", Class="bonus-tag")

    b_vert = html.DIV(Class="bonus-item")
    b_vert <= html.SPAN("┃", style={"lineHeight": "1"})
    b_vert <= html.SPAN("+7", Class="bonus-tag")

    b_cor = html.DIV(Class="bonus-item")
    b_cor <= html.SPAN("❖×5")
    b_cor <= html.SPAN("+10", Class="bonus-tag")

    bonus_box <= b_horiz
    bonus_box <= b_vert
    bonus_box <= b_cor
    bottom <= bonus_box

    board <= bottom
    self.container <= board

  def clicar_escadinha_ou_chao(self, ev):
    btn = ev.currentTarget
    if "azulejo-colocado" in btn.classList:
      for classe_cor, _ in TIPOS_AZULEJO:
        btn.classList.remove(classe_cor)
      btn.classList.remove("azulejo-colocado")
      btn.text = ""
      btn.attrs["data-cor-atual"] = ""
      self.pecas_ativas -= 1
    else:
      classe_cor, icone = TIPOS_AZULEJO[self.azulejo_atual]
      btn.classList.add(classe_cor)
      btn.classList.add("azulejo-colocado")
      btn.text = icone
      btn.attrs["data-cor-atual"] = classe_cor
      self.pecas_ativas += 1
    self.atualizar_contador()

  def clicar_parede(self, ev):
    btn = ev.currentTarget
    if "azulejo-colocado" in btn.classList:
      btn.classList.remove("azulejo-colocado")
      self.pecas_ativas -= 1
    else:
      btn.classList.add("azulejo-colocado")
      self.pecas_ativas += 1
    self.atualizar_contador()

  def revestir_parede(self, ev=None):
    for row_idx, slots in enumerate(self.pattern_rows):
      if all("azulejo-colocado" in s.classList for s in slots):
        cor_linha = slots[-1].attrs.get("data-cor-atual", "")
        for wall_slot in self.wall_matrix[row_idx]:
          if wall_slot.attrs.get("data-cor") == cor_linha:
            if "azulejo-colocado" not in wall_slot.classList:
              wall_slot.classList.add("azulejo-colocado")
              self.pecas_ativas += 1
            break
        for s in slots:
          for classe_cor, _ in TIPOS_AZULEJO:
            s.classList.remove(classe_cor)
          s.classList.remove("azulejo-colocado")
          s.text = ""
          self.pecas_ativas -= 1
    self.atualizar_contador()

  def alternar_modo_placar(self, ev):
    self.placar_completo = not self.placar_completo
    ev.currentTarget.text = (
        "Placar: 1-100 (Oficial)"
        if self.placar_completo
        else "Placar: 1-10 (Professor)"
    )
    self.desenhar()

  def marcar_ponto(self, ev):
    for s in self.score_slots:
      s.classList.remove("ativo")
    ev.currentTarget.classList.add("ativo")

  def completar_mosaico(self, ev=None):
    for row in self.wall_matrix:
      for slot in row:
        if "azulejo-colocado" not in slot.classList:
          slot.classList.add("azulejo-colocado")
          self.pecas_ativas += 1
    self.atualizar_contador()

  def resetar(self, ev=None):
    self.desenhar()

  def atualizar_contador(self):
    document["pontos"].text = str(self.pecas_ativas)


jogo = TabuleiroAzul("app-tabuleiro")
document["btn-revestir"].bind("click", jogo.revestir_parede)
document["btn-modo-placar"].bind("click", jogo.alternar_modo_placar)
document["btn-preencher"].bind("click", jogo.completar_mosaico)
document["btn-limpar"].bind("click", jogo.resetar)