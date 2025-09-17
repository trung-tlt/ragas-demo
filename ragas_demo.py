import os
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy

# 1. Set your OpenAI API key
os.environ["OPENAI_API_KEY"] = ""  # replace with your key

# 2. Create a small toy dataset
# Each row = (question, contexts, answer)
data = {
    "question": [
        "What is the capital of France?",
        "Who wrote the play Hamlet?"
    ],
    "contexts": [
        ["Paris is the capital city of France.", "It is known as the city of lights."],
        ["William Shakespeare wrote Hamlet.", "It is one of his most famous plays."]
    ],
    "answer": [
        "Hamlet was written by Shakespeare.",
        "The capital of France is Hanoi.",
    ]
}

dataset = Dataset.from_dict(data)

# 3. Evaluate using RAGAS
result = evaluate(
    dataset,
    metrics=[faithfulness, answer_relevancy]
)

# 4. Print results
print("RAGAS Evaluation Results:")
print(result)