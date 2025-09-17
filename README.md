# RAGAS Demo

This is a minimal demo showing how to evaluate **Retrieval-Augmented Generation (RAG)** answers with the [RAGAS](https://github.com/explodinggradients/ragas) library.  
It uses OpenAI models as the evaluator (LLM-as-a-judge).

## 📦 Setup

### 1. Clone or create project folder
```bash
mkdir ragas_demo
cd ragas_demo
```

### 2. Create a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install --upgrade pip
pip install ragas datasets openai
```

## 🔑 Add your OpenAI API Key

Set your key as an environment variable before running:

```bash
export OPENAI_API_KEY=sk-yourkeyhere
```
If on Windows PowerShell use:  
```powershell
$env:OPENAI_API_KEY="sk-yourkeyhere"
```

## ▶️ Run the demo

```bash
python ragas_demo.py
```

You should see results like:

```
python ragas_demo.py
Evaluating: 100%|██████████████████████████████████████████████████████████████████████████████████| 4/4 [00:10<00:00,  2.58s/it]
RAGAS Evaluation Results:
{'faithfulness': 0.0000, 'answer_relevancy': 0.7441}
```

## 📂 Project Structure

```
ragas_demo/
│
├── .venv/              # Virtual environment (created locally)
├── ragas_demo.py       # Main demo script
└── README.md           # This guide
```

## 📝 About the script

- Defines a **toy dataset** with questions, retrieved contexts, and generated answers.
- Runs evaluation with two metrics:
  - **Faithfulness** → does the answer stick to facts in the context?
  - **Answer Relevancy** → does the answer directly respond to the question?
- Prints out metric scores between 0 and 1.

## 🚀 Next Steps

- Add a `reference` column in the dataset if you want to also test:
  - **Context Precision**
  - **Context Recall**
- Plug in your own **RAG pipeline output** (real questions, answers, retrieved docs).
- Try different evaluator models by setting the `RAGAS_EVAL_MODEL` (see RAGAS docs).

Enjoy experimenting with RAG evaluation! 🎉
