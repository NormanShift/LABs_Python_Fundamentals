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

