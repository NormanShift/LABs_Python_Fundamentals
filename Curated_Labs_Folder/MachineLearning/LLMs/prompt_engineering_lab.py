from pathlib import Path
import ollama

MODEL = "llama3.2"
DATA = Path(__file__).parent # the folder this .py file is in

def ask(prompt, system=None, temperature=0.7):
    """Send one prompt to the model and return the answer as text."""
    messages = []

    if system:
        messages.append({"role": "system", "content": system})

    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(
        model=MODEL,
        messages=messages,
        options={"temperature": temperature}
    )
    
    return response.message.content

#----
# task 1

# General prompt
answer1 = ask("Write about bikes.")

print(answer1)

# More specific
answer2 = ask(
    "Give beginners exactly 3 short tips for choosing "
    "their first bicycle. Write the answer as a numbered "
    "list, with one sentence per tip."
)

print(answer2)

#----
# task 2

answer3 = ask("Can I rent a bike for my 10-year-old?")
print(answer3)

answer4 = ask("Can I rent a bike for my 10-year-old?", system="You are a friendly support agent for Brightline Bikes, a bike rental shop. Answer in at most 2 sentences.")

print(answer4)

#----
# task 3

prompt_str = (DATA / "brightline" / "rental_prices.txt").read_text()

question = f"""
Use the following price list to answer my question.

###
{prompt_str}
###

How much does an e-bike cost for 3 days?
"""

answer5 = ask(question)
print(answer5)

#----
# task 4

question_a = f"""
Here is a bicycle rental price list:

###
{prompt_str}
###

List the four bike types as bullet points.
Do not include prices or explanations.
"""

answer_a = ask(question_a)
print(answer_a)


question_b = f"""
Here is a bicycle rental price list:

###
{prompt_str}
###

Create a Markdown table with two columns:
Bike type and Price per day.
Include all four bike types.
"""

answer_b = ask(question_b)
print(answer_b)


question_c = f"""
Here is a bicycle rental price list:

###
{prompt_str}
###

Which bike type is the cheapest?
Answer with only one word.
"""

answer_c = ask(question_c)
print(answer_c)

#----
# task 5

