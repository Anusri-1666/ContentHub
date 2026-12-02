
PROMPTS = {
    "summary": """
    Summarize the source in a {length} format.
    Preserve the main ideas and facts.
    """,

    "quiz": """
    Create exactly {count} {difficulty}-difficulty
    multiple-choice questions based ONLY on the source.

    Follow this exact format for every question:

    QUESTION: Write the question here.
    A) First option
    B) Second option
    C) Third option
    D) Fourth option
    CORRECT ANSWER: Write the correct option letter.
    EXPLANATION: Explain why the answer is correct.

    IMPORTANT RULES:
    1. Every question must test a specific fact or concept from the source.
    2. Provide exactly four meaningful options.
    3. Only one option must be correct.
    4. Do not make all answers the same option.
    5. Avoid generic questions.
    6. Do not copy large paragraphs from the source as options.
    7. Do not repeat questions.
    8. Keep questions and options clear and concise.
    9. Do not include any information that is not in the source.
    10. Number questions from 1 onwards.
    """,

    "qa": """
    Create {count} useful questions and clear answers
    based only on the source.
    """,

    "notes": """
    Create organized study notes with headings,
    bullets, key terms and definitions.
    """,

    "simplify": """
    Explain the source in simple student-friendly language
    without changing its meaning.
    """,

    "key_points": """
    Extract the most important points as concise bullets.
    Do not add unsupported facts.
    """,

    "report": """
    Turn the source into a clear structured report
    with title and sections.
    """
}


def build_prompt(task, options=None):
    if task not in PROMPTS:
        raise ValueError(f"Unsupported transformation: {task}")

    o = options or {}

    return PROMPTS[task].format(
        length=str(o.get("length", "Medium")).lower(),
        count=o.get("count", 5),
        difficulty=str(o.get("difficulty", "Medium")).lower()
    )
