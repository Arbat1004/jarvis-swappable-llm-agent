# J.A.R.V.I.S. — A Swappable LLM Agent for Reading, Writing & Managing Files

J.A.R.V.I.S. is a small, local Python command-line assistant that uses an Ollama language model to read, write, and append to files. It also speaks responses and status updates through `pyttsx3`.

> The agent is designed for local use. Ollama handles all model responses, and file operations are performed on the machine running the script.

## Features

- Swappable Ollama language models
- Local file writing, appending, and reading
- Text-to-speech responses
- Colored terminal output
- Multi-line file data using `&&`
- Windows-friendly user-folder path guidance

## Requirements

- Python 3.9 or newer
- [Ollama](https://ollama.com/) running locally
- Windows, Linux, or macOS
- Audio support for text-to-speech

The Python dependencies are:

- `ollama`
- `pyttsx3`
- `termcolor`
- `create-pattern` (imported as `create_pattern`)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Arbat1004/jarvis-swappable-llm-agent.git
   cd jarvis-swappable-llm-agent
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   **Windows PowerShell**

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**

   ```bash
   source .venv/bin/activate
   ```

3. Install the Python packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Install Ollama and make sure the Ollama service is running.

5. Pull the default model:

   ```bash
   ollama pull qwen3.5:4b
   ```

## Run

Start J.A.R.V.I.S. from the repository directory:

```bash
python "J.A.R.V.I.S..py"
```

Enter a natural-language command at the prompt. For example:

```text
Write "Hello from Jarvis" to C:\\Users\\YourName\\Desktop\\jarvis.txt
Read C:\\Users\\YourName\\Desktop\\jarvis.txt and summarize it
Append "Second line" to C:\\Users\\YourName\\Desktop\\jarvis.txt
close the program
```

The model decides whether to respond conversationally or return a file command.

## Changing the Model

Set the `AI` constant near the top of `J.A.R.V.I.S..py`:

```python
AI = "qwen3.5:4b"
```

Replace it with any Ollama model already available on your machine, then restart the program:

```bash
ollama pull llama3.2
```

```python
AI = "llama3.2"
```

List installed models with:

```bash
ollama list
```

## File Command Protocol

The assistant uses this internal, model-generated command format:

```text
COMMAND||PATH||DATA
```

| Command | Operation |
| --- | --- |
| `WFUNC` | Write a file |
| `AFUNC` | Append to a file |
| `RFUNC` | Read a file and give the model a follow-up task |
| `aiexit` | Exit the program |

Use `&&` to separate multiple lines in `DATA`. Windows paths should use escaped double backslashes in the model output, such as `C:\\Users\\Ahmad\\Desktop\\note.txt`.

## Troubleshooting

- **Ollama connection errors:** Confirm Ollama is running and that the selected model appears in `ollama list`.
- **Model not found:** Run `ollama pull <model-name>`.
- **No voice output:** Confirm the system has an available text-to-speech voice and audio device. The program will print a voice error instead of stopping.
- **Windows path errors:** Use an absolute path and double backslashes in the model instructions, for example `C:\\Users\\YourName\\Documents\\note.txt`.
- **Import errors:** Activate the virtual environment and run `pip install -r requirements.txt`.
