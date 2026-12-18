# ara1998 · Food Glossary Trilingual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Veinticinco términos de cocina en inglés, portugués y español.**

## Qué hace

Busca 25 términos de comida y cocina (técnicas, ingredientes, platos, utensilios) por categoría y texto libre en cualquiera de los tres idiomas: cada resultado muestra los nombres EN = PT = ES y el primero trae su definición en los tres idiomas.

## Demo (determinista, sin conexión)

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

Gráfico generado por la propia herramienta (`./bin/ara1998 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1998 serve        # http://127.0.0.1:19980
./bin/ara1998 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1998","porta":19980}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/glossary` | cálculo principal, cuerpo JSON como `exemplo/glossary.json` |

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

Un glosario de bolsillo, no un diccionario: 25 términos seleccionados, y los nombres regionales varían: el mismo corte, pescado o plato puede cambiar de nombre entre estados y países. Verifica el uso local cuando importe, sobre todo en alergias y compras en el mercado.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (19xx — Comida, Sabor y Orígenes).
