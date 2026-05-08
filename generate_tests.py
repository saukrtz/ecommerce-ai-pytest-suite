import os
import requests
import json
from dotenv import load_dotenv

# Path to the .env file in day5 folder
ENV_PATH = "/Users/as-mac-1224/Documents/genai/data_pipeline/gen_ai/day5/.env"
load_dotenv(ENV_PATH)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

def get_source_code(file_path):
    with open(file_path, "r") as f:
        return f.read()

def generate_pytest_suite():
    source_code = get_source_code("pipeline/sales_transform.py")
    
    prompt = f"""
    You are a Senior Data Engineer. Generate a complete pytest suite for the following Python function.
    
    Source Code:
    ```python
    {source_code}
    ```
    
    Requirements:
    1. Positive tests (valid data).
    2. Null handling (missing customer_id, missing sales_amount).
    3. Edge cases (empty dataframe, all nulls, negative sales_amount).
    4. Use proper pytest conventions (fixtures if helpful, descriptive test names).
    5. Include necessary imports (pandas, pytest, and the function itself).
    
    IMPORTANT: Provide ONLY the code for 'tests/test_sales_transform.py'. Do not include any explanation or markdown outside the code block.
    """
    
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "system",
                "content": "You are a professional Python developer specializing in data engineering and unit testing."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.1
    }
    
    print("🚀 Connecting to Groq API (Llama 3.1 8b)...")
    response = requests.post(GROQ_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        content = response.json()['choices'][0]['message']['content']
        # Extract code block if LLM included markdown
        if "```python" in content:
            content = content.split("```python")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()
            
        with open("tests/test_sales_transform.py", "w") as f:
            f.write(content)
        print("✅ Success! Pytest suite generated in 'tests/test_sales_transform.py'")
    else:
        print(f"❌ Error: {response.status_code} - {response.text}")

if __name__ == "__main__":
    generate_pytest_suite()
