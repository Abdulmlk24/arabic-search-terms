# Arabic search terms

[العربية](README.md) · [PyPI](https://pypi.org/project/arabic-search-terms/) · [Try the Arabic notebook in Colab](https://colab.research.google.com/github/Abdulmlk24/arabic-search-terms/blob/main/demo.ipynb)

A reader types **أوقات المكتبة** (library hours). Your catalogue lists **اوقات المَكْتَبة**. The missing hamza and extra vowel marks can break a literal match. This small Python module lets you compare the words while keeping the original title for display.

## Install

Python 3.9 or later. No runtime dependencies.

```sh
python -m pip install arabic-search-terms
```

## Rank titles and explain a match

```python
from arabic_terms import coverage, terms

titles = ["خدمات المكتبة", "اوقات المَكْتَبة", "خريطة الجامعة"]
index = [(title, terms(title)) for title in titles]

query = terms("أوقات المكتبة")
for title, words in sorted(index, key=lambda item: coverage(query, item[1]), reverse=True):
    print(f"{coverage(query, words):.0%} | {title}")
```

```text
100% | اوقات المَكْتَبة
50% | خدمات المكتبة
0% | خريطة الجامعة
```

The second title contains only one of the two query words. To see which word is missing, use `query - terms("خدمات المكتبة")`. The result contains the normalized spelling `اوقات`.

## Matching rules

`terms(text, *, fold_ta=False)` returns a frozen set of unique words. It removes common Arabic vowel marks and tatweel, maps أ إ آ ٱ to ا and ى to ي, normalizes Arabic and Persian digits to ASCII, and applies Unicode case folding. Punctuation and underscores separate words. Short words and the definite article stay intact.

```python
from arabic_terms import terms

assert terms("قاعة ٢") == terms("قاعة 2")
assert terms("كتاب") != terms("الكتاب")
assert terms("مدرسة") != terms("مدرسه")
assert terms("مدرسة", fold_ta=True) == terms("مدرسه", fold_ta=True)
```

Use the same options for queries and documents. Folding ة to ه can help with informal spelling but can also merge distinct words.

`coverage(query, document)` takes two sets. It divides the number of shared terms by the number of distinct query terms. An empty query scores zero. Extra words in the document carry no penalty.

## When a perfect match is misleading

Both **الحجز متاح** (booking is available) and **الحجز غير متاح** (booking is unavailable) score 100% for the first phrase. Word coverage ignores negation and word order. Use it to shortlist results and read the full sentence before drawing conclusions.

## Tests and feedback

From the repository root, run `python -m unittest discover -s tests -v`. For a [matching issue](https://github.com/Abdulmlk24/arabic-search-terms/issues/new), include a short fictional query, a candidate title and the result you expected. Please leave private records out of public reports.

[MIT license](LICENSE)
