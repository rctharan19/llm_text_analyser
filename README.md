# 🧠 LLM Text Analyser

A lightweight Python utility that uses a Large Language Model (LLM) to analyse text and return structured insights — including sentiment, key topics, a one-sentence summary, confidence score, and word count.

---

## 📋 Features

- **Sentiment Detection** — Classifies text as `positive`, `negative`, or `neutral`
- **Confidence Score** — Returns a float (0.0 – 1.0) indicating model certainty
- **Key Topics Extraction** — Identifies the top topics discussed in the text
- **Auto Summary** — Generates a concise one-sentence summary
- **Word Count** — Returns the total word count of the input text
- **Structured JSON Output** — All results returned as a clean, parseable dict

---

## 📁 Project Structure

```
llm-text-analyser/
│
├── analyse_text.py       # Core analysis function + test runner
├── README.md             # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Access to an LLM API (e.g. Anthropic Claude, OpenAI, etc.)
- Your own implementations of:
  - `call_llm_safe(prompt, system_message, max_tokens, temperature)` — wraps your LLM API call
  - `safe_parse_json(text)` — safely parses a JSON string, returns `None` on failure

### Installation

```bash
git clone https://github.com/your-username/llm-text-analyser.git
cd llm-text-analyser
```

No external dependencies beyond your LLM client library.

---

## 🔧 Usage

```python
from analyse_text import analyse_text

text = "Machine learning has revolutionised how we approach complex problems."

result = analyse_text(text)
print(result)
```

### Example Output

```json
{
  "sentiment": "positive",
  "confidence": 0.95,
  "key_topics": ["machine learning", "technology", "innovation"],
  "summary": "The text enthusiastically highlights the transformative impact of machine learning across various domains.",
  "word_count": 12
}
```

---

## 🧪 Running the Tests

The script includes three built-in sample texts covering positive, negative, and neutral tones:

```bash
python analyse_text.py
```

### Sample Output

```
============================================================
TEXT 1: Machine learning has revolutionised how we approach...
============================================================
  Sentiment  : 😊  POSITIVE  (confidence: 95%)
  Topics     : machine learning, NLP, image recognition
  Summary    : The text highlights the exciting and broad applications of ML.
  Word Count : 42

============================================================
TEXT 2: The model failed to converge after 500 epochs...
============================================================
  Sentiment  : 😟  NEGATIVE  (confidence: 92%)
  Topics     : model training, hyperparameter tuning, deadlines
  Summary    : The author is frustrated by a model that won't converge before a deadline.
  Word Count : 38
```

---

## 📐 JSON Schema

The LLM is prompted to return responses strictly in this schema:

```json
{
  "sentiment": "positive | negative | neutral",
  "confidence": 0.0,
  "key_topics": ["topic1", "topic2", "topic3"],
  "summary": "One sentence summary of the text.",
  "word_count": 0
}
```

---

## ⚠️ Error Handling

If the LLM call fails or returns unparseable output, `analyse_text()` returns an error dict:

```python
{"error": "Could not parse JSON", "raw": "<raw LLM response>"}
```

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](LICENSE)
