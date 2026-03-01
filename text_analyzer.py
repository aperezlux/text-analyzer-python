import sys


def normalize_text(text: str) -> str:
    """
    Normaliza el texto:
    - Convierte a minúsculas
    - Elimina puntuación común
    - Elimina espacios extra
    """
    if not text or not text.strip():
        raise ValueError("El texto está vacío.")

    punctuation = '.,;:!?()[]{}"\''
    text = text.lower()

    for p in punctuation:
        text = text.replace(p, "")

    # Eliminar espacios extra
    text = " ".join(text.split())

    return text


def tokenize(text: str) -> list[str]:
    """
    Divide el texto en tokens separados por espacio.
    """
    if not text:
        return []
    return text.split(" ")


class TextAnalyzer:
    def __init__(self, text: str):
        self.original_text = text
        self.normalized_text = ""
        self.tokens = []
        self.counts = {}
        self.unique_tokens = set()

    def analyze(self):
        self.normalized_text = normalize_text(self.original_text)
        self.tokens = tokenize(self.normalized_text)

        self.counts = {}
        for token in self.tokens:
            self.counts[token] = self.counts.get(token, 0) + 1

        self.unique_tokens = set(self.tokens)

    def report(self):
        if not self.tokens:
            print("No hay datos para analizar.")
            return

        total_tokens = len(self.tokens)
        total_unique = len(self.unique_tokens)

        print("\n===== REPORTE =====")
        print(f"Total de tokens: {total_tokens}")
        print(f"Tokens únicos: {total_unique}")

        # Top 10 más frecuentes
        sorted_tokens = sorted(
            self.counts.items(),
            key=lambda x: x[1],
            reverse=True
        )

        print("\nTop 10 tokens más frecuentes:")
        for token, count in sorted_tokens[:10]:
            print(f"{token}: {count}")

        # Longitud promedio
        avg_length = sum(len(t) for t in self.tokens) / total_tokens
        print(f"\nLongitud promedio de palabra: {avg_length:.2f}")

        # Palabra más larga y más corta
        max_len = max(len(t) for t in self.tokens)
        min_len = min(len(t) for t in self.tokens)

        longest = [t for t in self.unique_tokens if len(t) == max_len]
        shortest = [t for t in self.unique_tokens if len(t) == min_len]

        print(f"Palabras más largas ({max_len}): {longest}")
        print(f"Palabras más cortas ({min_len}): {shortest}")

    def query(self, word: str):
        word = word.lower()
        total = len(self.tokens)

        if word not in self.counts:
            print("La palabra no aparece en el texto.")
            return

        freq = self.counts[word]
        percentage = (freq / total) * 100

        print(f"\nFrecuencia: {freq}")
        print(f"Porcentaje: {percentage:.2f}%")

        if freq == 1:
            print("Clasificación: RARA")
        elif freq >= 5:
            print("Clasificación: COMÚN")
        else:
            print("Clasificación: NORMAL")


def read_from_file():
    path = input("Ingrese la ruta del archivo: ")
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("Error: Archivo no encontrado.")
        sys.exit(1)
    except OSError:
        print("Error: Ruta inválida o problema de lectura.")
        sys.exit(1)


def read_from_console():
    print("Pegue el texto (escriba END en una línea nueva para finalizar):")
    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    text = "\n".join(lines)

    if not text.strip():
        print("Error: Texto vacío.")
        sys.exit(1)

    return text


def main():
    print("Seleccione modo:")
    print("1 - Leer desde archivo")
    print("2 - Ingresar texto por consola")

    option = input("Opción: ")

    if option == "1":
        text = read_from_file()
    elif option == "2":
        text = read_from_console()
    else:
        print("Opción inválida.")
        sys.exit(1)

    analyzer = TextAnalyzer(text)
    analyzer.analyze()
    analyzer.report()

    while True:
        word = input("\nIngrese una palabra para consultar (exit para salir): ")
        if word.lower() == "exit":
            break
        analyzer.query(word)


if __name__ == "__main__":
    main()