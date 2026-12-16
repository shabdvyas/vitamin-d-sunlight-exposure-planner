"""Estimates sensible sunlight exposure minutes by Indian city latitude, season and skin tone, balancing vitamin D and sunburn risk.
Pure standard library. Run directly for a demo - no input needed.
Author: Shabd Vyas - AI Engineer | https://shabdvyas.in
"""
from dataclasses import dataclass


@dataclass
class Entry:
    """One row of demo data for Vitamin D Sunlight Exposure Planner."""
    label: str
    uv_index: float
    skin_type: float
    note: str


DATA = [
    Entry('Delhi, May noon', 11, 4, 'very high UV'),
    Entry('Bengaluru, January', 7, 4, 'mild winter sun'),
    Entry('Chennai, March', 10, 5, 'coastal glare'),
    Entry('Sagwara, December', 5, 4, 'pleasant morning'),
    Entry('Mumbai, monsoon', 4, 3, 'cloud cover'),
    Entry('Jaipur, October', 8, 4, 'clear desert sky'),
]


def score(entry):
    """Combine both metrics into one comparable score."""
    return round(entry.uv_index * 0.6 + entry.skin_type * 1.4, 2)


def analyse(entries):
    """Return totals, averages and extremes for the dataset."""
    total_a = sum(e.uv_index for e in entries)
    total_b = sum(e.skin_type for e in entries)
    ranked = sorted(entries, key=score, reverse=True)
    return {
        "count": len(entries),
        "total_uv_index": round(total_a, 2),
        "total_skin_type": round(total_b, 2),
        "average_uv_index": round(total_a / len(entries), 2),
        "average_skin_type": round(total_b / len(entries), 2),
        "best": ranked[0],
        "lowest": ranked[-1],
        "ranked": ranked,
    }


def verdict(value, average):
    """Classify a value against the dataset average."""
    if value >= average * 1.25:
        return "well above average"
    if value >= average:
        return "above average"
    if value >= average * 0.75:
        return "slightly below average"
    return "needs attention"


def recommendations(stats):
    """Build practical next-step advice from the analysis."""
    tips = ['Morning sun before 10 am is gentler.', 'Never stay out until skin reddens.', 'Ask a doctor before taking supplements.']
    best = stats["best"]
    advice = [f"Strongest entry: {best.label} ({best.note})."]
    advice.extend(tips)
    advice.append(
        f"Average uv_index is {stats['average_uv_index']}; "
        "focus first on entries marked 'needs attention'."
    )
    return advice


def format_table(entries, average_a):
    """Render entries as a clean fixed-width table."""
    lines = [
        f"{'Item':<38} {'uv_index':>12} {'skin_type':>12}  Verdict",
        "-" * 92,
    ]
    for e in entries:
        lines.append(
            f"{e.label:<38} {e.uv_index:>12} {e.skin_type:>12}  "
            f"{verdict(e.uv_index, average_a)} - {e.note}"
        )
    return "\n".join(lines)


def main():
    print("=" * 92)
    print("Vitamin D Sunlight Exposure Planner")
    print("Plan safe sunlight exposure by city, season and skin tone")
    print("=" * 92)
    stats = analyse(DATA)
    print(format_table(stats["ranked"], stats["average_uv_index"]))
    print()
    print(f"Entries analysed : {stats['count']}")
    print(f"Total uv_index      : {stats['total_uv_index']}")
    print(f"Total skin_type     : {stats['total_skin_type']}")
    print(f"Average uv_index    : {stats['average_uv_index']}")
    print(f"Best             : {stats['best'].label}")
    print(f"Lowest           : {stats['lowest'].label}")
    print()
    print("Recommendations:")
    for i, tip in enumerate(recommendations(stats), 1):
        print(f"  {i}. {tip}")
    print()
    print("Author: Shabd Vyas - AI Engineer | https://shabdvyas.in")


if __name__ == "__main__":
    main()
