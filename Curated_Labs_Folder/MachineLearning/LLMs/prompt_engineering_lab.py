from pathlib import Path
import ollama

MODEL = "llama3.2"
DATA = Path(__file__).parent # the folder this .py file is in
BRIGHTLINE = DATA / "brightline"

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

prompt_str = (BRIGHTLINE / "rental_prices.txt").read_text()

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
messages_text = (BRIGHTLINE / "customer_messages.txt").read_text()

# Split into individual messages and remove empty entries
customer_messages = [
    message.strip()
    for message in messages_text.split("---")
    if message.strip()
]

print(f"\nNumber of customer messages: {len(customer_messages)}")


# Zero-Shot classification - The model receives instructions but no examples.

zero_shot_results = []

for message in customer_messages:
    prompt = f"""
    Classify the following customer message into exactly one category:
    booking, repair, complaint, damage or other.

    Answer with only the category name.

    Customer message:
    {message}
    """

    answer = ask(prompt)
    zero_shot_results.append(answer.strip())

print(zero_shot_results)


# Few-shot classification - The model receives three examples before classifying each message.

few_shot_results = []

for message in customer_messages:
    prompt = f"""
    Classify customer messages into exactly one category:
    booking, repair, complaint, damage or other.

    Answer with only the category name.

    Examples:

    Message: Can I reserve two bikes for Saturday?
    Category: booking

    Message: My bicycle brakes are broken.
    Category: repair

    Message: I'm unhappy with the customer service.
    Category: complaint

    Now classify this message:

    Message: {message}
    Category:
    """

    answer = ask(prompt)
    few_shot_results.append(answer.strip())

print(few_shot_results)

# Compare results - Display both classifications for each customer message.

print("\n--- ZERO-SHOT VS. FEW-SHOT COMPARISON ---")

for i, message in enumerate(customer_messages):
    print(f"\nMessage {i + 1}:")
    print(message)
    print(f"Zero-shot: {zero_shot_results[i]}")
    print(f"Few-shot:  {few_shot_results[i]}")


# Check whether the model followed the requested output format
valid_categories = {"booking", "repair", "complaint", "damage", "other"}

zero_valid = sum(
    answer.lower() in valid_categories
    for answer in zero_shot_results
)

few_valid = sum(
    answer.lower() in valid_categories
    for answer in few_shot_results
)

print("\n--- SUMMARY ---")
print(f"Zero-shot valid categories: {zero_valid}/{len(customer_messages)}")
print(f"Few-shot valid categories:  {few_valid}/{len(customer_messages)}")


#----
# task 6: