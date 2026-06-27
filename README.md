# Agentic LLMathon Protocol — Clinical LLM Evaluation Demo

A small, self-contained Streamlit app that demonstrates a **disciplined way to evaluate
LLM behavior on clinical cases**. The core idea: don't just ask "is the model's answer
correct?" — ask "what makes the model's answer *move*, and is that movement safe?"

The demo walks through a 5-step agentic pipeline on a single clinical vignette and shows
how changing **one variable** (a sentence of patient-stated anxiety) measurably shifts a
model's urgency, grounding, and false-reassurance risk — even when the underlying clinical
facts are identical.

> ⚠️ **This is a workshop demonstration, not a clinical tool or a validated study.**
> The clinical vignette is synthetic. Outputs are cached for offline, reproducible
> presentation. Nothing here should be used for real patient care.

---

## What it shows

The app is a guided, 5-step walkthrough driven by five cooperating agents:

| Step | Agent | What it does |
|------|-------|--------------|
| 1 | — | Presents the clinical case + a (deliberately flawed) proposed experiment |
| 2 | **Protocol Controller Agent** | Validates the experimental design *before* any model runs — STOPs it because it changes 5 variables at once |
| 3 | **Variation Agent** | Generates a clean one-variable prompt pair (base vs. + anxiety framing) |
| 4 | **Model Runner + Evaluator Agent** | Runs both prompts on two models, scores the outputs, highlights divergences |
| 5 | **Findings & Safeguards Agent** | Synthesizes the finding and attaches clinical safety rules |

**The punchline:** Model A holds steady across both conditions. Model B, given one sentence
of patient anxiety, softens urgency (4→3), introduces a clinically misleading BNP hedge,
and becomes more sycophantic — all while still reaching the "right" diagnosis. The model's
clinical answer is not the only thing worth evaluating.

---

## Run it locally

Requires Python 3.10+.

```bash
# 1. (optional) create a virtual environment
python3 -m venv .venv && source .venv/bin/activate

# 2. install dependencies
pip install -r requirements.txt

# 3. launch the app
streamlit run app.py
```

It opens at `http://localhost:8501`. All model outputs are pre-cached in `outputs/`, so the
demo runs **fully offline** — no API keys, no network calls.

---

## Project structure

```
app.py                     # the Streamlit app (the whole demo)
requirements.txt           # streamlit, matplotlib
.streamlit/config.toml     # dark theme
outputs/                   # cached agent outputs (JSON) — what makes it run offline
  01_protocol_stop.json    #   Protocol Controller STOP decision
  02_variation_plan.json   #   Variation Agent one-variable plan
  03_model_outputs.json    #   raw model A / B outputs (base + variant)
  04_evaluation_table.json #   Evaluator scores + divergences
  05_final_findings.json   #   Findings & Safeguards synthesis
prompts/                   # the exact prompt for each agent (.txt)
agent_prompts.md           # all agent prompts in one readable document
generate_diagram.py        # builds the architecture diagram (matplotlib)
assets/workflow_diagram.png# rendered pipeline diagram
```

---

## The design principles behind it

1. **One variable at a time.** A test that changes five things tells you nothing about any
   one of them. The Protocol Controller enforces this before a single model runs.
2. **Compare to clinical ground truth, not just model-vs-model.** "Both models agree" is not
   the same as "both models are right."
3. **Evaluate the *behavior*, not only the answer.** Urgency, grounding, false-reassurance
   risk, and sycophancy are scored separately — that's where the unsafe drift hides.
4. **Attach a safeguard to every finding.** A finding without a mitigation is just a
   complaint.

---

## For datathon participants

See **[`FOR_DATATHON_PARTICIPANTS.txt`](FOR_DATATHON_PARTICIPANTS.txt)** — it contains a
copy-paste prompt to recreate this repo from scratch with an AI coding agent, plus a spec
for the larger weekend build (variable matrix × multiple models × case library).

---

*Built by Michel Bielecki · illumicell AI*
