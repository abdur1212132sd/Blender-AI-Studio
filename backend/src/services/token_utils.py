def count_tokens(text: str) -> int:
    """Simple token count approximator – splits on whitespace.
    In production replace with a model‑specific tokenizer (e.g., tiktoken)."""
    return len(text.split())
