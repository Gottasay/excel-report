from collections import defaultdict
import pymorphy2

morph = pymorphy2.MorphAnalyzer()


def normalize(word: str) -> str:
    return morph.parse(word)[0].normal_form


def analyze_lines(lines):
    stats = defaultdict(lambda: {"total": 0, "per_line": []})

    for line_index, line in enumerate(lines):
        words = line.strip().split()

        line_counts = defaultdict(int)

        for word in words:
            norm = normalize(word.lower())
            line_counts[norm] += 1

        # обновляем total
        for word, count in line_counts.items():
            stats[word]["total"] += count

        # обновляем per_line
        for word in stats:
            stats[word]["per_line"].append(line_counts.get(word, 0))

    return stats