import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

response_1 = model.prompt(
    "What is a Python list?",
    system=tutor_rule,
)
print("Call 1 (list):")
print(response_1.text())
print("-" * 40)

response_2 = model.prompt(
    "What is a Python dictionary?",
    system=tutor_rule,
)
print("Call 2 (dictionary - independent):")
print(response_2.text())
print("-" * 40)