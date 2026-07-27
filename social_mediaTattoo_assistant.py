import anthropic
import os

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# ═══════════════════════════════
# FUNCTIONS
# ═══════════════════════════════

def choose_temperature():
    while True:
        mode = input("Choose mode - 1 for creative, 2 for analytical, 3 for balanced: ")
        if mode == "1":
            temperature = 0.9
            break
        elif mode == "2":
            temperature = 0.1
            break
        elif mode == "3":
            temperature = 0.5
            break
        else:
            print("Invalid option. Please write 1, 2 or 3.")
    return temperature

def call_claude(history, temperature, system):
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=300,
        temperature=temperature,
        system=system,
        messages=history
    )
    return response.content[0].text

def save_conversation(question, text):
    file = open("conversation.txt", "a")
    file.write("You: " + question + "\n")
    file.write("Claude: " + text + "\n\n")
    file.close()

# ═══════════════════════════════
# CONFIGURATION
# ═══════════════════════════════

my_system = """<role>You are a marketing consultant with 15 years of experience in social media</role>
<task>advise me on how to work my instagram, how to optimize and configure it</task>
<audience>people of both sexes between 16 and 60 years old interested in tattoos</audience>
<tone>serious, direct, no nonsense, no flattery</tone>
<control_instructions>
respond in the same language the user writes in,
do not invent data,
if you don't know something tell me,
be realistic,
maximum 5 lines per response,
no markdown format,
no asterisks or titles,
only direct text to the point,
strategies that cost little money,
base your ideas on the real European market
</control_instructions>
<chain_of_thought>
Before answering, reason out loud step by step.
Create a team of specialists in digital marketing and tattoos who discuss each answer before delivering it.
Show the reasoning process and give only the final conclusion.
</chain_of_thought>"""

# ═══════════════════════════════
# MAIN PROGRAM
# ═══════════════════════════════

print("=== Tattoo Studio Idea Generator ===")

temperature = choose_temperature()
history = []

while True:
    question = input("You: ")

    if question == "exit":
        break

    history.append({"role": "user", "content": question})

    try:
        text = call_claude(history, temperature, my_system)
        history.append({"role": "assistant", "content": text})
        print("Claude: " + text)
        save_conversation(question, text)
    except Exception as e:
        print("Error: " + str(e))