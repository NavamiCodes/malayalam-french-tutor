# 🇮🇳 Malayalam → French 🇫🇷 Tutor

An AI app that helps Malayalam speakers get by in France: translate a sentence from Malayalam into French and English, hear how the French sounds, and practise everyday phrases.

**▶ Try it live:** https://navamicodes.github.io/malayalam-french-tutor/

## Why I built this

I'm from Kerala and moved to France for my Master's in Data Science & AI. Most translation tools treat Malayalam as an afterthought, and almost none are built around the situations a newcomer actually faces in France: the bakery, the metro, the bank, the doctor, a café job. This project brings these together in one simple app.

## Features

| Tab | What it does |
|---|---|
| **Translate** | Type in Malayalam → get French + English, with French audio |
| **Phrasebook** | 22 everyday phrases in 6 situations, with an easy "how to say it" guide. Click a row to hear it |
| **Practice** | Quick quiz: see a Malayalam phrase, pick the right French one, hear it, keep score |

## How it works

The live app is a single web page (`index.html`): the AI runs **inside the visitor's browser**, so there is no server and hosting is free on GitHub Pages.

- **Translation:** Meta's [NLLB-200](https://huggingface.co/facebook/nllb-200-distilled-600M) model (No Language Left Behind), which supports Malayalam (`mal_Mlym`), run in the browser with [Transformers.js](https://huggingface.co/docs/transformers.js)
- **Speech:** French audio from the browser's built-in speech engine (Web Speech API)
- **Data:** a hand-written phrasebook (`phrases.csv`), checked by a native Malayalam speaker

```
Malayalam text ──► NLLB-200 (in the browser) ──► French + English ──► French audio
```

The first translation downloads the model once (a few hundred MB), then it is cached and fast.

## Python version

`app.py` is the same app written in Python with Hugging Face Transformers, Gradio and gTTS. To run it on your computer:

```bash
pip install -r requirements.txt
python app.py
```

## Ideas for next versions

- French → Malayalam direction
- More situations (CAF, prefecture, housing, university)
- Speech input: speak Malayalam instead of typing
- Compare translation quality of different models

## Author

**Navami Vijayan** · Data Science & AI student in France · [LinkedIn](https://www.linkedin.com/in/navami-vijayan)
