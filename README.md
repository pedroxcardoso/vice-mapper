<p align="center"><img src="docs/banner.png" alt="vice-mapper" width="100%"></p>

<p align="center"><img src="docs/logo.png" alt="logo" width="120"></p>

<h3 align="center">O guia dos segredos do GTA 6 que mora dentro do Claude Code</h3>

<p align="center">Pergunta onde fica, ele marca no mapa e te dá o passo a passo, sem spoiler.</p>

---

> ⚠️ **Projeto de fã, sem afiliação com a Rockstar Games ou a Take-Two.** O mapa é © Rockstar Games. Leia o [AVISO-LEGAL.md](AVISO-LEGAL.md).

## O que ele faz

```
/vice-mapper onde fica o OVNI?
/vice-mapper tô no capítulo 3 em Port Gellhorn, tenho 30 min, monta uma rota
/vice-mapper [print do sonho] qual meu código da instalação?
```

- 🗺️ **Marca no mapa**: desenha os pins numerados e a rota em cima do mapa de Leonida.
- 🔎 **Pesquisa o que não sabe**: se o segredo não está na base, ele procura na web, confere com imagem e adiciona o ponto novo.
- 🙈 **Sem spoiler**: respeita o capítulo em que você está.
- 👽 **Lê seu print**: manda a foto do sonho do OVNI que ele te diz o seu código (cada jogador tem um diferente).

<p align="center"><img src="docs/exemplo.png" alt="Exemplo de mapa marcado" width="70%"></p>

## Segredos já mapeados

| Segredo | Onde | Posição |
|---|---|---|
| 👽 Abdução por OVNI | Kelly County, a leste de Port Gellhorn (à noite) | ✅ conferida no jogo |
| 🛸 Instalação secreta dos aliens | Pista de pouso ao sul de Hamlet | ✅ conferida no jogo |
| 🚗 Eclipse verde do Velozes e Furiosos | Vespucci Island, Rialto Islands | ✅ conferida no mapa do jogo |
| 🤡 Susto do Pennywise | Haymarket, oeste de Ocean Beach (depois da meia-noite) | ≈ aproximada |
| 🥚 Ninho de ovos na torre | Torre vermelha e branca em Bluegrass | ≈ aproximada |
| 🦍 Skunk Ape (Pé-Grande) | Sul do Cottonmouth Lake, Grassrivers | ≈ aproximada |
| 🛥️ Barco do Michael (GTA V) | Casa do Jason, Key Lento | ≈ aproximada |

## Instalar

1. Baixe o repositório e copie a pasta para as skills do Claude Code:
   ```bash
   git clone https://github.com/pedroxcardoso/vice-mapper ~/.claude/skills/vice-mapper
   ```
2. Instale o Pillow (para desenhar os pins):
   ```bash
   pip install pillow
   ```
3. Abra o Claude Code e digite `/vice-mapper` + sua pergunta.

## Estrutura

```
vice-mapper/
├── SKILL.md            # instruções da skill para o Claude
├── data/pontos.json    # base de segredos (coordenadas de 0 a 1 no mapa)
├── scripts/marcar.py   # desenha os pins e salva em saida/
├── assets/mapa.png     # mapa de Leonida (© Rockstar Games)
├── docs/               # logo, banner e exemplo
├── AVISO-LEGAL.md      # direitos autorais, fontes e termos
└── LICENSE             # MIT (só para o código e textos deste projeto)
```

## Usar o script direto

```bash
python scripts/marcar.py --ids ovni_port_gellhorn,ovni_instalacao
python scripts/marcar.py --categoria carro
python scripts/marcar.py --perto 0.42,0.38 --raio 0.08
```

## Contribuir
Achou um segredo ou um pin no lugar errado? Abra uma issue com **print do mapa do jogo** mostrando o local. É assim que um ponto passa de "aproximado" para "conferido".

## Direitos autorais e fontes
- **Grand Theft Auto**, **GTA VI**, **Leonida**, **Vice City** e o mapa são propriedade da **Rockstar Games / Take-Two Interactive**. Projeto de fã, gratuito, sem fins lucrativos e sem afiliação.
- A licença MIT cobre só o código e os textos originais deste projeto, **não o mapa**.
- Titular de direitos que quiser a remoção de algum material: abra uma issue e ele será retirado.
- As fontes consultadas, os termos de uso e os detalhes estão em **[AVISO-LEGAL.md](AVISO-LEGAL.md)**.

---
<p align="center">Feito por <a href="https://instagram.com/pedrocardoso.dev">@pedrocardoso.dev</a> com Claude Code</p>
