import ollama

MODEL = "llama3.2"

response = ollama.chat(model="llama3.2", messages=[{"role": "user", "content": "Explain what a large language model is in two sentences."}])

answer = response.message.content

print(answer)

print("tokens in your prompt:", response.prompt_eval_count)

print("tokens in the answer:", response.eval_count)

print("word count in answer:", len(answer.split()))

