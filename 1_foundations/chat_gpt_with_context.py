from openai import OpenAI

# Initialize client (secure)
import os
from pathlib import Path

# Read API key from environment. Do NOT hard-code keys in source.
api_key = os.getenv("OPENAI_API_KEY")

# Optional: if python-dotenv is installed, load .env from repo root
if not api_key:
    try:
        from dotenv import load_dotenv
        dotenv_path = Path(__file__).resolve().parents[1] / ".env"
        load_dotenv(dotenv_path)
        api_key = os.getenv("OPENAI_API_KEY")
    except Exception:
        pass

if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY environment variable is not set.\n"
        "Set it in PowerShell before running this script:\n"
        "  $env:OPENAI_API_KEY = 'sk-...'\n"
        "Or create a .env file at the repo root with: OPENAI_API_KEY=sk-...\n"
        "DO NOT commit API keys to git."
    )

client = OpenAI(api_key=api_key)

# Function to load context from file
def load_context(file_path):
    """Reads a text file and returns its content."""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

# Function to send user input + context to GPT
def ask_gpt_with_context(prompt_text, context_text):
    """Combines user input and context, then sends to GPT."""
    full_input = f"Context:\n{context_text}\n\nUser Query:\n{prompt_text}"

    response = client.responses.create(
        model="gpt-5-nano",
        input=full_input,
        store=True,
    )

    return response.output_text

# --- Main Program ---
# context_file = "C:\Users\mukeshk\Git_Bash_Repos\AI_agents\silpa_de.txt"  # Replace with your actual file path
# context_file = r"C:\Users\mukeshk\Git_Bash_Repos\AI_agents\silpa_de.txt"
# context_file = r"C:\Users\mukeshk\Git_Bash_Repos\AI_agents\Mukesh_Kumar_DA.txt"
from pathlib import Path
context_file = Path(__file__).resolve().parents[1] / "Mukesh_Kumar_DA.txt"
try:
    context = load_context(context_file)
except FileNotFoundError:
    print(f"⚠️ Could not find {context_file}. Continuing without context.")
    context = ""

user_prompt = input("ask anything: ")

output = ask_gpt_with_context(user_prompt, context)

print("\nResponse from GPT:\n")
print(output)
