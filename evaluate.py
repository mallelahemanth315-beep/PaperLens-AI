import pymupdf
import re

STOP_WORDS = {
    "what", "is", "the", "a", "an",
    "of", "how", "are", "does", "why"
}


def get_words(text):
    words = set(re.findall(r"\b\w+\b", text.lower()))
    return words - STOP_WORDS


def best_sentence(text, query_words):
    sentences = re.split(r"(?<=[.!?])\s+", text)

    return max(
        (len(query_words & get_words(s)) for s in sentences),
        default=0
    )


pages = []

for filename in ["machine-learning.pdf", "renewable-energy.pdf"]:
    with pymupdf.open(filename) as doc:
        for number, page in enumerate(doc, start=1):
            pages.append({
                "file": filename,
                "page": number,
                "text": page.get_text().strip()
            })

tests = [
    ("What does classification predict?", "machine-learning.pdf", 1),
    ("How do solar panels work?", "renewable-energy.pdf", 1),
    ("Wind turbines generate electricity", "renewable-energy.pdf", 1),
    ("Training 65 Validation 78 Testing 86", "machine-learning.pdf", 2),
    ("Classification categories spam", "machine-learning.pdf", 1),
    ("Solar panels sunlight electricity", "renewable-energy.pdf", 1),
    ("Wind turbines moving air", "renewable-energy.pdf", 1),
    ("Hydro flowing water", "renewable-energy.pdf", 1)
]

correct = 0

for question, expected_file, expected_page in tests:
    words = get_words(question)

    ranked = sorted(
        pages,
        key=lambda p: best_sentence(p["text"], words),
        reverse=True
    )

    best = ranked[0]

    passed = (
        best_sentence(best["text"], words) > 0
        and best["file"] == expected_file
        and best["page"] == expected_page
    )

    if passed:
        correct += 1

    print("Question:", question)
    print("Result:", "PASS" if passed else "FAIL")
    print("Selected:", best["file"], "Page", best["page"])
    print()

accuracy = correct / len(tests) * 100

print(f"Top-1 retrieval accuracy: {accuracy:.1f}%")