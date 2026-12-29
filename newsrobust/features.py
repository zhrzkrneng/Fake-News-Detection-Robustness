"""Style features: how a text is written, without which words it uses."""
import re

import numpy as np

NAMES = ["words", "sentence_length", "sentence_spread", "word_length", "distinct_words", "readability",
         "capitals", "exclamations", "questions", "commas", "digits", "straight_quotes", "curly_quotes",
         "double_spaces"]


def style(text):
    words = re.findall(r"[^\W\d_]+", text)
    n, c = max(len(words), 1), max(len(text), 1)
    lengths = [k for k in (len(s.split()) for s in re.split(r"[.!?]+", text)) if k] or [0]
    syllables = sum(max(len(re.findall(r"[aeiouy]+", w.lower())), 1) for w in words)
    return [len(words), np.mean(lengths), np.std(lengths), sum(map(len, words)) / n,
            len({w.lower() for w in words}) / n,
            206.835 - 1.015 * n / len(lengths) - 84.6 * syllables / n,      # Flesch reading ease
            sum(ch.isupper() for ch in text) / c, text.count("!") / n, text.count("?") / n,
            text.count(",") / n, sum(ch.isdigit() for ch in text) / c,
            (text.count('"') + text.count("'")) / n, sum(text.count(q) for q in "“”‘’") / n,
            text.count("  ") / n]


def style_matrix(texts):
    return np.array([style(t) for t in texts], np.float32).reshape(-1, len(NAMES))
