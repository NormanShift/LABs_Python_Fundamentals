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

"""
Task 5 observations:
- Both zero-shot and few-shot produced valid category names (8/8).
- The approaches disagreed on 5 of the 8 messages.
- Few-shot examples influenced the classifications but did not improve format compliance in this experiment.
- Classification accuracy requires checking the original messages.
"""


#----
# task 6:

membership_text = (BRIGHTLINE / "membership.txt").read_text()

# Combine the price list and membership information
facts = f"""
Rental prices:
###
{prompt_str}
###

Membership rules:
###
{membership_text}
###
"""

# Ask for the number only
question_number = f"""
Use the following information to answer the question:

{facts}

A member rents 2 e-bikes for 4 days.
What is the total price?

Answer with only the number.
"""

answer_number = ask(question_number)
print("Number only:", answer_number)

# Ask for a step-by-step calculation
question_steps = f"""
Use the following information to answer the question:

{facts}

A member rents 2 e-bikes for 4 days.
What is the total price?

Calculate step by step.
Show the original price and apply each discount.
Then give the final total.
"""

answer_steps = ask(question_steps)
print("\nStep-by-step answer:")
print(answer_steps)

# Calculate the correct answer using Python
daily_price = 35
number_of_bikes = 2
number_of_days = 4

original_price = daily_price * number_of_bikes * number_of_days

three_day_discount = original_price * 0.85
member_discount = three_day_discount * 0.90

print("\nPython calculation:")
print("Original price:", original_price)
print("After 15% discount:", three_day_discount)
print(f"After 10% membership discount: {member_discount:.2f}")


"""
Task 6 observations:
- The number-only prompt produced different answers across runs.
- The model did not consistently calculate the discounts correctly.
- Temperature 0 made the results more predictable.
- Python confirmed the correct total as 214.20 euro.
"""

#----
# task 7: Say what to do, not only what not to do

# Negative instruction
question_negative = """
Explain how e-bike batteries work.
Don't use technical words.
"""

answer_negative = ask(question_negative)
print("\n--- NEGATIVE INSTRUCTION ---")
print(answer_negative)

# Positive instruction
question_positive = """
Explain how e-bike batteries work.
Use words a 12-year-old understands.
Compare the battery to something from everyday life.
"""

answer_positive = ask(question_positive)
print("\n--- POSITIVE INSTRUCTION ---")
print(answer_positive)


"""
Task 7 observations:
- Both prompts produced understandable explanations.
- The negative prompt used simpler vocabulary than expected and included an everyday analogy without being asked.
- The positive prompt followed the instruction to include an analogy but introduced more technical terminology.
- Both responses contained factual inaccuracies.
- In this experiment, the positive prompt was not clearly better than the negative prompt.
- Positive instructions provide clearer guidance, but do not guarantee better or more accurate answers.
"""