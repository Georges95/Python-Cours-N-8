def clean_text(text: str) -> str:
    text = text.strip().lower()

    for ch in [".", ",", "!", "?", ":", ";", "(", ")", '"', "'"]:
        text = text.replace(ch, " ")

    while "  " in text:
        text = text.replace("  ", " ")
    return text


def analyze_text(text: str) -> None:
    cleaned = clean_text(text)

    if cleaned == "":
        print("Texte vide.")
        return

    words = cleaned.split(" ")

    total_chars = len(text)
    total_words = len(words)
    unique_words = set(words)

    print()
    print("=== Analyse du texte ===")
    print(f"Caractères (texte brut) : {total_chars}")
    print(f"Mots (nettoyés)         : {total_words}")
    print(f"Mots uniques            : {len(unique_words)}")

    # fréquence des mots
    freqs: dict[str, int] = {}

    for w in words:
        if w in freqs:
            freqs[w] += 1
        else:
            freqs[w] = 1

    # trier par fréquence décroissante
    sorted_words = sorted(freqs.items(), key=lambda item: item[1], reverse=True)

    print()
    print("Top 5 mots les plus fréquents :")
    top = sorted_words[:5]
    for word, count in top:
        print(f"- {word} : {count}")


def main() -> None:
    print("=== Analyseur de texte ===")
    text = input("Entre un texte : ")
    analyze_text(text)


if __name__ == "__main__":
    main()
