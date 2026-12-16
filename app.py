import random
import tempfile

import gradio as gr
import pandas as pd
from gtts import gTTS
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

MODEL_NAME = "facebook/nllb-200-distilled-600M"
LANGS = {"French": "fra_Latn", "English": "eng_Latn"}

phrases = pd.read_csv("phrases.csv")
_tokenizer = None
_model = None


def load_model():
    global _tokenizer, _model
    if _model is None:
        _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, src_lang="mal_Mlym")
        _model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)
    return _tokenizer, _model


def translate_to(text, lang_code):
    tokenizer, model = load_model()
    inputs = tokenizer(text, return_tensors="pt")
    output = model.generate(
        **inputs,
        forced_bos_token_id=tokenizer.convert_tokens_to_ids(lang_code),
        max_new_tokens=200,
    )
    return tokenizer.batch_decode(output, skip_special_tokens=True)[0]


def speak_french(text):
    if not text.strip():
        return None
    path = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False).name
    gTTS(text, lang="fr").save(path)
    return path


def translate(text):
    if not text or not text.strip():
        return "", "", None
    french = translate_to(text, LANGS["French"])
    english = translate_to(text, LANGS["English"])
    return french, english, speak_french(french)


def show_phrases(situation):
    table = phrases if situation == "All" else phrases[phrases.situation == situation]
    return table[["malayalam", "french", "how_to_say", "english"]].rename(
        columns={
            "malayalam": "Malayalam",
            "french": "French",
            "how_to_say": "How to say it",
            "english": "English",
        }
    )


def phrase_audio(evt: gr.SelectData, table):
    row = table.iloc[evt.index[0]]
    return speak_french(row["French"])


def new_question():
    row = phrases.sample(1).iloc[0]
    wrong = phrases[phrases.french != row.french].sample(3).french.tolist()
    choices = wrong + [row.french]
    random.shuffle(choices)
    return (
        f"## {row.malayalam}",
        gr.update(choices=choices, value=None),
        row.french,
        "",
    )


def check_answer(choice, correct, score):
    if choice is None:
        return "Pick an answer first.", score
    if choice == correct:
        score += 1
        return f"✅ Correct! Score: {score}", score
    return f"❌ Not quite. The answer is: **{correct}**. Score: {score}", score


with gr.Blocks(title="Malayalam → French Tutor") as demo:
    gr.Markdown(
        "# 🇮🇳 Malayalam → French 🇫🇷 Tutor\n"
        "Helping Malayalam speakers get by in France: translate, listen, and practise."
    )

    with gr.Tab("Translate"):
        source = gr.Textbox(label="Type in Malayalam", placeholder="ഉദാ: എനിക്ക് ഒരു കാപ്പി വേണം")
        go = gr.Button("Translate", variant="primary")
        french_out = gr.Textbox(label="French")
        english_out = gr.Textbox(label="English")
        audio_out = gr.Audio(label="Listen to the French")
        gr.Examples(
            ["എനിക്ക് ഒരു കാപ്പി വേണം", "റെയിൽവേ സ്റ്റേഷൻ എവിടെയാണ്?", "എന്റെ പേര് നവമി"],
            inputs=source,
        )
        go.click(translate, source, [french_out, english_out, audio_out])

    with gr.Tab("Phrasebook"):
        situation = gr.Dropdown(
            ["All"] + sorted(phrases.situation.unique()), value="All", label="Situation"
        )
        table = gr.Dataframe(show_phrases("All"), interactive=False, wrap=True)
        gr.Markdown("Click a row to hear the French.")
        phrase_sound = gr.Audio(label="Listen")
        situation.change(show_phrases, situation, table)
        table.select(phrase_audio, table, phrase_sound)

    with gr.Tab("Practice"):
        question = gr.Markdown()
        options = gr.Radio(label="What is this in French?", choices=[])
        answer = gr.State("")
        score = gr.State(0)
        result = gr.Markdown()
        with gr.Row():
            check = gr.Button("Check", variant="primary")
            nxt = gr.Button("Next question")
        check.click(check_answer, [options, answer, score], [result, score])
        nxt.click(new_question, None, [question, options, answer, result])
        demo.load(new_question, None, [question, options, answer, result])

if __name__ == "__main__":
    demo.launch()
