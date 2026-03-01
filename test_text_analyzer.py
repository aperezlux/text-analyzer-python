from text_analyzer import normalize_text, tokenize, TextAnalyzer

# Test normalización
assert normalize_text("Hola, Mundo!! Python 3.") == "hola mundo python 3"

# Test tokenización
tokens = tokenize("hola mundo python 3")
assert tokens == ["hola", "mundo", "python", "3"]

# Test conteo
analyzer = TextAnalyzer("Hola hola mundo")
analyzer.analyze()
assert analyzer.counts["hola"] == 2
assert analyzer.counts["mundo"] == 1
assert len(analyzer.unique_tokens) == 2

print("Todas las pruebas pasaron correctamente.")