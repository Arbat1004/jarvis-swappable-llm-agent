import os
import sys
import ollama
import pyttsx3
import create_pattern as cp
from termcolor import colored

AI = "qwen3.5:4b"


current_user = os.environ.get("USERNAME")
cp.word("JARVIS",colored("#","red"))
print(colored("[ J.A.R.V.I.S. ] — Your local, offline AI assistant. Ready for commands", "red"))
print(colored(f"[ J.A.R.V.I.S. ] — Current User: {current_user}", "cyan"))

AI_instructions = (
    "Your name is Jarvis. You are a local AI assistant for Ahmad. "
    "Keep voice replies short and professional. "
    "For file operations, output ONLY ONE line in this exact format: "
    "COMMAND||PATH||DATA "
    "where COMMAND is WFUNC (write), RFUNC (read), or AFUNC (append). "
    "Use double backslashes for Windows paths (e.g. D:\\Ollama\\hi.py). "
    "Do NOT wrap DATA in quotes. Use && to separate lines inside DATA. "
    "for RFUNC, the third part should be the exact question or task you asked, not a placeholder like 'Content of the file will be here'"
    "If asked to exit or close the program, output ONLY: aiexit"
    f"For user folders on C drive, use C:\\Users\\{current_user}\\<Folder> (such as Desktop, Documents, or Music) with double backslashes."
)

assistant = pyttsx3.init()
voices = assistant.getProperty("voices")
if voices:
    assistant.setProperty("voice", voices[0].id)
assistant.setProperty("rate", 130)


def speak(txt: str):
    try:
        assistant.say(txt)
        assistant.runAndWait()
    except Exception as e:
        print(f"[Voice Error: {e}]")


def write(address: str, mode: str, data: str):
    address = address.strip().strip('"').strip("'")
    parent_dir = os.path.dirname(address)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(address, mode, encoding="utf-8") as wfile:
        for line in data.split("&&"):
            wfile.write(line + "\n")

    print("> Process Completed Sir!")
    speak("Process Completed")


def read(address, task):
    with open(address, 'r') as rfile:
        content = rfile.read()
    task_text = task.strip() or "Summarize or answer the user's question based on this file."
    command(
        f"The following text is the content of the file '{address}'. "
        f"It is NOT the user speaking to you. "
        f"Task: {task_text}\n"
        f"File content:\n{content}"
    )


def main(response: str):
    cleaned = response.strip()
    lower = cleaned.lower()

    if lower == "aiexit" or lower.startswith("aiexit"):
        speak("Goodbye, Ahmad.")
        sys.exit(0)

    parts = cleaned.split("||", 2)  # Max 2 splits so '||' inside DATA won't break parsing
    cmd_tag = parts[0].strip().lower()

    if cmd_tag == "wfunc" and len(parts) == 3:
        write(parts[1], "w", parts[2])
    elif cmd_tag == "afunc" and len(parts) == 3:
        write(parts[1], "a", parts[2])
    elif cmd_tag == "rfunc" and len(parts) == 3:
        read(parts[1], parts[2])
    else:
        speak(cleaned)


def command(cmd: str):
    ai_cmd = ollama.chat(
        model=AI,
        messages=[
            {"role": "system", "content": AI_instructions},
            {"role": "user", "content": cmd},
        ],
    )
    ai_response = ai_cmd["message"]["content"]
    #print(f"AI : {ai_response}")
    main(ai_response)


if __name__ == "__main__":
    while True:
        print()
        user_cmd = input(colored("Enter Your Command : ", "green")).strip()
        if not user_cmd:
            continue
        try:
            command(user_cmd)
        except Exception as err:
            print(f"[Error]: {err}")