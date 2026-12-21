import ollama

MODEL = "llama3.2"

response = ollama.chat(model="llama3.2", messages=[{"role": "user", "content": "Explain what a large language model is in two sentences."}])

answer = response.message.content

print(answer)

print("tokens in your prompt:", response.prompt_eval_count)

print("tokens in the answer:", response.eval_count)

print("word count in answer:", len(answer.split()))

# task 4: Reusability
def ask(prompt, temperature=0.7):
    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}],
        options = {"temperature": temperature}
    )

    return response.message.content

prompt = "Say hello in three different languages."

answer = ask(prompt) # Testing the function

print(answer)

#------

prompt_bike = "Suggest one name for a new bike shop. Answer with the name only."

variance = 0.0

# Running ask() 3 times with temperature 0 as the variance variable.
answer = ask(prompt_bike, variance)
print(answer)

variance = 1.5
# And now 3 times with temperature 1.5
answer = ask(prompt_bike, variance)
print(answer)

# Short answer: Same answer with 0 and different answers with 1.5.

#----
# task 6
ask_alex = "My name is Alex."

ask_name = "What is my name?"

result_name = ask(ask_alex)

print(result_name)

answer_name = ask(ask_name)

print(answer_name)

# Observation: The model doesn't store previous output about our name.

#----
# task 7

ask_version = "What is the newest version of Python you know about?"

ask_news = "What happened in the news yesterday?"

answer_ver = ask(ask_version)

answer_news = ask(ask_news)

print(answer_ver)
print(answer_news)

# Answer: The model has no internet access. It reports that it's training was cut of in the year 2023. The model answers best to it's abilities.

#----
# task 8

ask_berry = "How many times does the letter r appear in the word strawberry?"

answer_berry = ask(ask_berry)

print(answer_berry)

answer_berry_py = 'strawberry'.count('r')

print(answer_berry_py)

# Answer: The model is randomly wrong since it sees only tokens, while Python count() is right every time.

#----
# task 9: Written answer

""" First, the LLM chatbot converts your prompt (text) into tokens. Tokens can be whole words, parts of words or punctuation. It then constructs the answer by predicting the next token, using patterns learned during training on huge datasets. This process repeats until the answer is complete. Randomness can be controlled by adjusting the temperature. """