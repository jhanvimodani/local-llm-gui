import ollama

response = ollama.chat(
    model='qwen3:latest',
    messages=[
        {'role': 'user', 'content': 'Hello'}
    ]
)

print(response['message']['content'])