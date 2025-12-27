import json
import os
from dotenv import load_dotenv
# from google import genai
from google.genai import Client
from scanner.scan_repo import scan_repo
# from openai import OpenAI


# ==================================================
# Environment Setup
# ==================================================
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("❌ GEMINI_API_KEY missing in .env")


PROJECT_ROOT = "/home/soumya/Desktop/personal/cskPWA/cbse-paper-gen"

# ==================================================
# Helper: Load text files safely
# ==================================================
def load_file(path: str) -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Missing required file: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()

# ==================================================
# Load Agent Configuration
# ==================================================
try:
    MISMATCH_REPORT = load_file("reports/mismatch_report.md")
    SYSTEM_IDENTITY = load_file("agent.system.md")
    EXECUTION_RULES = load_file("agent.rules.md")
    TASK_PROMPT = load_file("prompts/day1_critical.txt")
except Exception as e:
    raise RuntimeError(f"❌ Failed to load agent files: {e}")

print("🔍 Scanning project (read-only)...")
files = scan_repo(PROJECT_ROOT)

FILE_INDEX = "\n".join(sorted(files.keys()))


# ==================================================
# Build Gemini-Compatible Input (SINGLE STRING)
# ==================================================
FULL_INPUT = f"""
{MISMATCH_REPORT}
{SYSTEM_IDENTITY}

==================================================
EXECUTION RULES (NON-NEGOTIABLE)
==================================================
{EXECUTION_RULES}

==================================================
CURRENT TASK
==================================================
{TASK_PROMPT}

==================================================
PROJECT FILE INDEX (READ ONLY)
==================================================
{FILE_INDEX}

You must:
1. Identify files eligible for deletion (Day 1–2 plan)
2. Explain WHY each file is unsafe / deprecated
3. Ask for explicit confirmation before deletion==================================================
PROJECT FILE INDEX (READ ONLY)
==================================================
{FILE_INDEX}

You must:
1. Identify files eligible for deletion (Day 1–2 plan)
2. Explain WHY each file is unsafe / deprecated
3. Ask for explicit confirmation before deletion
""".strip()

# ==================================================
# Gemini Client (Interactions API)
# ==================================================
client = Client(api_key=GEMINI_API_KEY)

# ==================================================
# Run Agent
# ==================================================
def run_agent():
    print("🚀 AI Agent starting (Gemini Interactions API)")
    print("📄 Task: DAY 1–2 (CRITICAL)")
    print("🤖 Model: gemini-3-pro-preview")
    print("-" * 70)

    try:
        # ✅ SWITCH TO STABLE METHOD
        response = client.models.generate_content(
        model="gemini-3-pro-preview", # Use a known stable model ID
        contents=FULL_INPUT
        )

        print("\n🧠 AGENT OUTPUT\n" + "=" * 70)

         # ✅ Guaranteed text extraction
        if hasattr(response, "text") and response.text:
            print(response.text.strip())
        else:
            print("⚠️ Gemini returned no text. Check prompt clarity.")


    except Exception as e:
        print("\n❌ Agent execution failed")
        print(str(e))


# ==================================================
# Entry Point
# ==================================================
if __name__ == "__main__":
    run_agent()
