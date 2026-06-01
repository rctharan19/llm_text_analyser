def analyse_text(text):
    """
    Use an LLM to analyse a piece of text and return structured insights.
    Returns a dict with sentiment, topics, summary, and confidence.
    """
    system = """
    You are a text analysis engine. Always return ONLY valid JSON with this exact schema:
    {
      "sentiment": "positive" | "negative" | "neutral",
      "confidence": <float between 0.0 and 1.0>,
      "key_topics": ["topic1", "topic2", "topic3"],
      "summary": "<one sentence summary>",
      "word_count": <integer>
    }
    Return ONLY the JSON object. No markdown. No explanation.
    """
    prompt = f"Analyse the following text:\n\n{text}"
    reply, err = call_llm_safe(prompt, system_message=system,
                               max_tokens=300, temperature=0.0)
    if err:
        return {"error": err}
    parsed = safe_parse_json(reply)
    if parsed is None:
        return {"error": "Could not parse JSON", "raw": reply}
    return parsed
# ── Test on three different texts ─────────────────────────────────────────
sample_texts = [
    """
    Machine learning has revolutionised how we approach complex problems.
    From image recognition to natural language processing, the applications
    are endless and incredibly exciting for the future of technology.
    """,
    """
    The model failed to converge after 500 epochs. Training loss remained
    stuck at 2.3 despite multiple hyperparameter tuning attempts. The deadline
    is tomorrow and nothing seems to be working.
    """,
    """
    Gradient descent is an optimisation algorithm used to minimise the loss
    function during model training. It iteratively updates parameters in the
    direction of the steepest descent of the gradient.
    """
]
for i, text in enumerate(sample_texts, 1):
    print(f"{'='*60}")
    print(f"TEXT {i}:{text.strip()[:80]}...")
    print(f"{'='*60}")
    result = analyse_text(text)
    if "error" in result:
        print(f"❌ Error: {result['error']}")
    else:
        sentiment_emoji = {"positive": "😊", "negative": "😟", "neutral": "😐"}
        emoji = sentiment_emoji.get(result.get("sentiment", "neutral"), "❓")
        print(f"  Sentiment  : {emoji}  {result.get('sentiment', 'N/A').upper()}  "
              f"(confidence: {result.get('confidence', 0):.0%})")
        print(f"  Topics     : {', '.join(result.get('key_topics', []))}")
        print(f"  Summary    : {result.get('summary', 'N/A')}")
        print(f"  Word Count : {result.get('word_count', 'N/A')}")
    print()
