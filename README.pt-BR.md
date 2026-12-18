# ara1998 · Food Glossary Trilingual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Vinte e cinco termos de cozinha em inglês, português e espanhol.**

## O que faz

Busque 25 termos de comida e cozinha (técnicas, ingredientes, pratos, utensílios) por categoria e texto livre em qualquer um dos três idiomas: cada resultado mostra os nomes EN = PT = ES e o primeiro traz a definição nos três idiomas.

## Demo (determinística, offline)

```bash
./bin/ara1998 demo
./bin/ara1998 glossary exemplo/glossary.json
```

```json
{
  "category": "technique",
  "query": "",
  "count": 8,
  "total_terms": 25,
  "matches": "simmer = cozinhar em fogo baixo = cocer a fuego lento · blanch = branquear = blanquear · sear = selar = sellar · fold = incorporar delicadamente = incorporar con suavidad · proof = fermentar (massa) = leudar · temper = temperar (chocolate) = atemperar · deglaze = deglaçar = desglasar · julienne = cortar em juliana = cortar en juliana",
  "first_en": "simmer",
  "first_pt": "cozinhar em fogo baixo",
  "first_es": "cocer a fuego lento",
  "definition_en": "Cook gently just below boiling, with lazy bubbles.",
  "definition_pt": "Cozinhar suavemente logo abaixo da fervura, com bolhas preguiçosas.",
  "definition_es": "Cocer suavemente justo antes del hervor, con burbujas perezosas.",
  "warnings": []
}
```

![Screenshot](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1998 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1998 serve        # http://127.0.0.1:19980
./bin/ara1998 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1998","porta":19980}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/glossary` | cálculo principal, corpo JSON como `exemplo/glossary.json` |

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

Um glossário de bolso, não um dicionário: 25 termos selecionados, e os nomes regionais variam — o mesmo corte, peixe ou prato pode mudar de nome entre estados e países. Confira o uso local quando importar, especialmente em alergias e compras no mercado.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (19xx — Comida, Sabor & Origens).
