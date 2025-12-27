import os
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

# 1. Setup Gemini
client = genai.Client()

# 2. Define paths
CHAT_MEMORY_FILE = "memory/chat_dump.txt"
OUTPUT_FILE = "reference/expected_structure.json"

def build_reference():
    # Check if memory file exists
    if not os.path.exists(CHAT_MEMORY_FILE):
        print(f"❌ Error: {CHAT_MEMORY_FILE} not found.")
        print(">> Please create the folder 'memory' and a file 'chat_dump.txt' inside it.")
        print(">> Paste our recent conversation history into that text file.")
        return

    print("🧠 Reading chat history...")
    chat_content = open(CHAT_MEMORY_FILE, "r", encoding="utf-8").read()

    if len(chat_content) < 50:
        print("❌ Error: Chat history is empty or too short.")
        return

    print("🤖 Gemini is analyzing your architecture rules...")
    
    # 3. The Prompt for the Knowledge Agent
    prompt = f"""
    You are the Knowledge Agent for a software project.
    
    INPUT: A chat history between a developer and an AI.
    TASK: Extract the agreed-upon FILE STRUCTURE and CODING RULES.
    
    OUTPUT: A valid JSON object where:
    - Keys are file paths (e.g., "src/components/Button.tsx")
    - Values are the rules for that file (e.g., "Required. Must use React.memo")
    
    Example Output:
    {{
      "src/app.tsx": "Required. Must initialize Firebase.",
      "src/legacy/old_code.ts": "Forbidden. Delete this file.",
      "styles/main.css": "Optional."
    }}

    RAW CHAT HISTORY:
    {chat_content[:30000]} 
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        # Clean markdown formatting if present
        clean_json = response.text.replace("```json", "").replace("```", "").strip()
        
        # Validate JSON
        data = json.loads(clean_json)
        
        # Save to file
        os.makedirs("reference", exist_ok=True)
        with open(OUTPUT_FILE, "w") as f:
            json.dump(data, f, indent=2)
            
        print(f"✅ Success! Reference rules saved to: {OUTPUT_FILE}")
        print("   (You can open this JSON file to see what rules Gemini extracted)")

    except Exception as e:
        print("❌ Failed to generate reference:", e)

if __name__ == "__main__":
    build_reference()