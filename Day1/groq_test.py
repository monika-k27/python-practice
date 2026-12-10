import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

tutor_rule = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

conversation = model.conversation()
response = conversation.prompt(
    "What is Python?",
    system=tutor_rule
)

print(response.text())