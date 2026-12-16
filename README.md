# 🇮🇳 Malayalam → French 🇫🇷 Tutor

An AI app that helps Malayalam speakers get by in France: translate a sentence from Malayalam into French and English, hear how the French sounds, and practise everyday phrases.

**▶ Try it live:** _link coming soon (Hugging Face Spaces)_

## Why I built this

I'm from Kerala and moved to France for my Master's in Data Science & AI. Most translation tools treat Malayalam as an afterthought, and almost none are built around the situations a newcomer actually faces in France: the bakery, the metro, the bank, the doctor, a café job. This project brings these together in one simple app.

## Features

| Tab | What it does |
|---|---|
| **Translate** | Type in Malayalam → get French + English, with French audio |
| **Phrasebook** | 22 everyday phrases in 6 situations, with an easy "how to say it" guide. Click a row to hear it |
| **Practice** | Quick quiz: see a Malayalam phrase, pick the right French one, keep score |

## How it works

- **Translation:** Meta's [NLLB-200](https://huggingface.co/facebook/nllb-200-distilled-600M) model (No Language Left Behind), which supports Malayalam (`mal_Mlym`), loaded with Hugging Face Transformers
- **Speech:** French audio generated with gTTS
- **Interface:** Gradio web app, hosted on Hugging Face Spaces
- **Data:** a hand-written phrasebook (`phrases.csv`), checked by a native Malayalam speaker

```
Malayalam text ──► NLLB-200 ──► French + English ──► gTTS ──► French audio
```

## Run it on your computer

```bash
pip install -r requirements.txt
python app.py
```

Then open the link shown in the terminal. The first translation takes a minute while the model downloads.

## Ideas for next versions

- French → Malayalam direction
- More situations (CAF, prefecture, housing, university)
- Speech input: speak Malayalam instead of typing
- Compare translation quality of different models

## Author

**Navami Vijayan** · Data Science & AI student in France · [LinkedIn](https://www.linkedin.com/in/navami-vijayan)
