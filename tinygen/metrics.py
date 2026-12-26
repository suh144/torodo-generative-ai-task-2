"""Simple measures of generated text."""
from .ngram import tokenize


def distinct_n(lines, n=2):
    """Share of n-grams that are unique, across all lines together.

    Tokenise each line with tokenize(). Count every n-gram of n consecutive
    tokens inside a line (do not join lines). Return
    (number of different n-grams) / (total number of n-grams), or 0.0 if
    there are no n-grams at all.
    Example: ["a b c .", "a b d ."] has 6 bigrams, 5 of them different -> 5/6.
    """
    raise NotImplementedError("TODO: distinct_n")


def copy_rate(generated, training_lines):
    """Share of generated lines that are exactly equal to a training line.

    Return 0.0 for an empty list.
    """
    raise NotImplementedError("TODO: copy_rate")
