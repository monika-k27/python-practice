import llm

model = llm.get_model("groq/openai/gpt-oss-120b")

conversation = model.conversation()

response_1 = conversation.prompt(
    "My name is Monisha."
)

print("Call 1:")
print(response_1.text())
print("-" * 40)

response_2 = conversation.prompt(
    "What is my name?"
)

print("Call 2:")
print(response_2.text())
print("-" * 40)