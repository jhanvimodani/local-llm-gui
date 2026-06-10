# Local LLM GUI

A simple desktop chatbot built with Python, CustomTkinter, and Ollama.

## Features

* Local AI chatbot
* Modern GUI using CustomTkinter
* Powered by Ollama and Qwen3
* Runs completely on your computer
* No API key required

## Technologies Used

* Python
* CustomTkinter
* Ollama
* Qwen3

## Installation

1. Clone the repository

```bash
git clone https://github.com/jhanvimodani/local-llm-gui.git
cd local-llm-gui
```

2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies

```bash
pip install customtkinter ollama
```

4. Download the model

```bash
ollama pull qwen3
```

5. Run the application

```bash
python gui.py
```

## Project Structure

```text
local-llm-gui
│
├── gui.py
├── test.py
├── README.md
└── .gitignore
```

## Future Improvements

* Conversation memory
* Multi-turn chat
* Screenshot analysis
* Voice input
* Voice output
* Better UI design

## Author

Jhanvi Modani

