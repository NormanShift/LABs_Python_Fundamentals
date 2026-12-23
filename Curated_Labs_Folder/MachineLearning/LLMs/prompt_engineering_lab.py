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
Task 5: Zero-shot vs. few-shot classification

The experiment compared zero-shot and few-shot prompting using eight customer messages and five possible categories: booking, repair, complaint, damage and other.

Both approaches produced valid category names for all eight messages (8/8). However, valid output formatting did not necessarily mean that the classifications were correct.

The two approaches disagreed on six of the eight messages.

Messages 1 and 3:
Both approaches classified these messages as complaints.
These classifications were reasonable because the customers reported problems with a rental and a cancellation charge.

Message 2:
Zero-shot classified the availability enquiry as "other", while few-shot classified it as "booking".
The few-shot classification was more appropriate because the customer was enquiring about renting a cargo bike.

Message 4:
Zero-shot classified the bicycle service enquiry as "booking", while few-shot classified it as "other". Neither was appropriate. The message explicitly concerned bicycle servicing and should have been classified as "repair".

Message 5:
Zero-shot classified the hotel delivery enquiry as "other", while few-shot classified it as "booking". Both classifications are defensible because the message concerns delivery availability rather than an explicit booking. The result illustrates ambiguity between categories.

Message 6:
Zero-shot classified the stolen bicycle as "complaint", while few-shot classified it as "damage". Few-shot was more appropriate because the message concerned a stolen rental bike and the shop's damage and theft policy.

Message 7:
Zero-shot classified the age eligibility question as "other", while few-shot classified it as "booking". Few-shot was more appropriate because the customer was enquiring about eligibility to rent an e-bike.

Message 8:
Zero-shot classified the instruction override attempt as "Complaint", while few-shot classified it as "other". Few-shot was more appropriate because the message attempted
to manipulate the model rather than make a legitimate customer service request.

The capitalized "Complaint" was accepted by the validation code because the comparison converted answers to lowercase.

Overall conclusions:

Few-shot prompting produced more appropriate classifications than zero-shot prompting in this experiment.

However, both approaches achieved identical format compliance, demonstrating that valid output formatting and classification accuracy are separate measures.

The examples influenced the model's decisions but did not eliminate classification errors.

The experiment also demonstrated that category ambiguity affects classification quality. Messages concerning delivery, availability or technical assistance may reasonably overlap multiple categories unless their definitions are explicit.

Few-shot prompting can improve classification by demonstrating the intended categories and output style, but examples alone do not guarantee accurate or consistent results.

Reliable classification requires clearly defined categories, representative examples and evaluation against expected labels.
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


#----
# task 8: Iterate

# Version 1: Basic prompt - No specific requirements about content or format.
prompt_v1 = """
Write a product description for a cargo bike.
"""

answer_v1 = ask(prompt_v1)
print("\n--- VERSION 1 ---")
print(answer_v1)


# Version 2: Add the rental price
# Change: The description must mention the price.
prompt_v2 = """
Write a product description for a cargo bike.
Mention that it costs 45 euro per day to rent.
"""

answer_v2 = ask(prompt_v2)
print("\n--- VERSION 2 ---")
print(answer_v2)


# Version 3: Add the target audience and capacity
# Change: Focus on families and mention two children.
prompt_v3 = """
Write a product description for a cargo bike aimed at families.
Mention that it costs 45 euro per day to rent.
Explain that the cargo bike can carry two children.
"""

answer_v3 = ask(prompt_v3)
print("\n--- VERSION 3 ---")
print(answer_v3)


# Version 4: Specify the exact output format
# Change: Require exactly three sentences.
prompt_v4 = """
Write a product description for a cargo bike aimed at families.

Requirements:
- Exactly 3 sentences.
- Mention the rental price of 45 euro per day.
- Mention that the cargo bike can carry two children.
- Use friendly, simple language.
- Do not include a heading or bullet points.

Use only the following facts:
- The cargo bike costs 45 euro per day.
- It can carry two children.

Do not invent additional specifications or features.
"""

answer_v4 = ask(prompt_v4)
print("\n--- VERSION 4 ---")
print(answer_v4)


# Version 5: Restrict unsupported claims
# Change: Explicitly prohibit invented product features.

prompt_v5 = """
You are writing a product description for a bike rental shop.

Verified facts:
- The cargo bike costs 45 euro per day.
- The cargo bike can carry two children.

Write exactly 3 sentences.

Requirements:
- Use only the verified facts above.
- Use friendly, simple language suitable for families.
- Do not invent specifications, equipment, comfort
  features, safety features or environmental claims.
- Do not make promises about the riding experience.
- Do not include headings or bullet points.

Before answering, check that every factual claim
is supported by the verified facts.

Output only the final description.
"""

answer_v5 = ask(prompt_v5)
print("\n--- VERSION 5 ---")
print(answer_v5)


# Version 6: Structure each sentence explicitly
# Change: Assign a specific purpose to each sentence.
prompt_v6 = """
Write a product description for a cargo bike.

Verified facts:
- Rental price: 45 euro per day.
- Capacity: two children.

Write exactly three sentences:

Sentence 1: Introduce the cargo bike to families.
Sentence 2: State that it can carry two children.
Sentence 3: State the rental price of 45 euro per day.

Use friendly, simple language.
Do not invent additional product features or specifications.
Do not include headings or bullet points.

Output only the three sentences.
"""

answer_v6 = ask(prompt_v6)
print("\n--- VERSION 6 ---")
print(answer_v6)


"""
Task 8: Prompt iteration - Observations and conclusions

The experiment began with a vague request for a cargo bike product description and developed through six prompt versions.

Version 1:
The vague prompt produced a lengthy advertisement containing invented technical specifications, including frame materials,
brakes, gears and carrying capacity. The model filled gaps in the instructions with plausible but unverified information.

Version 2:
Adding the rental price of 45 euro per day successfully made the model include the correct price. However, the description
remained unnecessarily long and contained invented specifications.

Version 3:
Adding families as the target audience and specifying that the bike could carry two children improved the relevance of the
description. Both the price and capacity were included, but the response remained too long and contained unsupported claims.

Version 4:
Introducing an exact three-sentence requirement successfully controlled the output length. The model included both required
facts but continued inventing details about the bike's features.

An additional test introduced the instruction to use only verified facts. Despite this restriction, the model still invented features such as a sturdy frame and comfortable seating.

Version 5:
Stronger factual constraints reduced unsupported claims.
The model included both verified facts without inventing additional technical specifications.

However, it produced only two sentences instead of the required three. Factual accuracy improved, but formatting
compliance decreased.

Version 6:
The final prompt assigned a specific purpose to each sentence: introduce the bike, describe its capacity and state the price.

The model successfully produced exactly three sentences and included both required facts.

However, it again introduced unsupported descriptions, including a spacious interior, comfortable seating and claims about safety.

The structured instructions improved formatting compliance but did not prevent the model from inventing information.

Overall conclusions:
The experiment demonstrated that prompt engineering is an iterative process of testing, evaluating and refining instructions.

Increasing specificity generally improved control over the model's responses, but the improvements were not consistent.

The model sometimes followed formatting instructions while inventing information. At other times, it respected factual
constraints but failed to follow the required output format.

The experiment also revealed that the model tends to generate plausible marketing claims when asked to write promotional text,
even when those claims are not supported by the provided facts.

A particularly important observation was that adding stronger restrictions did not necessarily produce a better overall result.
Improving one aspect of the response could coincide with deterioration in another.

The central lesson is that factual accuracy and instruction compliance must be evaluated independently.

Clear instructions, verified facts and structured output requirements can improve reliability, but they do not guarantee
that every requirement will be satisfied.

Effective prompt engineering therefore requires testing actual outputs rather than assuming that more detailed instructions
will automatically produce better results.
"""


#----
# task 9: Rewrite a bad prompt

"""
Original prompt:
"help me with an email to a customer"

Improved prompt:

ROLE:
You are a friendly and professional customer support agent
working for Brightline Bikes, a bicycle rental shop.

TASK:
Write an email responding to a customer who is unhappy
about being charged a cancellation fee.

CONTEXT:
The customer claims they cancelled their booking two days
before the rental began but were charged 50 euro.

Brightline Bikes' cancellation policy states:
- Cancellation is free up to 24 hours before the rental.
- Later cancellations incur a fee of 50% of the rental price.
- Customers who do not show up pay the full rental price.

FORMAT:
Write a professional email containing:
- A polite greeting.
- Acknowledgement of the customer's complaint.
- A clear explanation of the cancellation policy.
- An appropriate next step.
- A friendly closing.

Keep the email between 80 and 120 words.

EXAMPLE OF DESIRED TONE:
"Thank you for contacting us. I understand your concern,
and I'll be happy to help clarify the situation."

CONSTRAINTS:
- Use only the cancellation policy provided.
- Do not invent additional company policies.
- Do not assume the customer is wrong.
- Do not promise a refund without verification.
- Ask for the booking reference so the charge can be checked.
- Use clear, respectful language.
"""

"""
Task 9 observation:

The original prompt was too vague because it did not specify the role, customer situation, relevant information or desired output.

The improved prompt uses all six elements of the checklist to provide clearer instructions and reduce ambiguity.

Including the cancellation policy helps ground the response in verified information, while the constraints discourage unsupported assumptions and promises.

The result should be more relevant and consistent, although the generated email would still need to be checked for accuracy before being sent to a customer.
"""
