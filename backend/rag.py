def ask_llm(question: str):
    # Tady později připojíš Azure AI Search + Azure OpenAI
    if "azure" in question.lower():
        return "Azure je cloudová platforma od Microsoftu."
    return "Odpověď vygenerovaná modelem."
