import customtkinter as ctk
import ollama

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("800x600")
app.title("My Local LLM")

chat_box = ctk.CTkTextbox(app, width=750, height=450)
chat_box.pack(pady=10)

user_input = ctk.CTkEntry(app, width=600)
user_input.pack(pady=10)

def send_message():
    message = user_input.get()

    if not message:
        return

    chat_box.insert("end", f"You: {message}\n\n")
    user_input.delete(0, "end")

    response = ollama.chat(
        model="qwen3:latest",
        messages=[
            {"role": "user", "content": message}
        ]
    )

    answer = response["message"]["content"]

    chat_box.insert("end", f"AI: {answer}\n\n")
    chat_box.see("end")

send_button = ctk.CTkButton(
    app,
    text="Send",
    command=send_message
)
send_button.pack(pady=10)

app.mainloop()