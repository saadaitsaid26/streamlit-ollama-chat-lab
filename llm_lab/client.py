"""Appels Ollama en streaming et mesure des latences."""
import time

import ollama


def generate(model, messages, options, on_text=None):
    start = time.perf_counter()
    first, text, final = None, "", None
    for chunk in ollama.chat(model=model, messages=messages, options=options, stream=True):
        content = chunk.message.content or ""
        if content:
            if first is None:
                first = time.perf_counter() - start
            text += content
            if on_text:
                on_text(text)
        final = chunk
    elapsed = time.perf_counter() - start
    if final is None or not final.done:
        raise RuntimeError("Le flux Ollama s'est terminé sans réponse complète.")
    tokens, duration = final.eval_count, final.eval_duration
    metrics = {"Modèle": model, "Temps (s)": elapsed, "Tokens": tokens,
               "Tokens/s": tokens / (duration / 1e9) if tokens is not None and duration else None,
               "TTFT (s)": first}
    return text, metrics
