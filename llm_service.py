import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def analyze_nutrition(food):

    prompt = f"""
You are a nutrition expert.

Analyze the following food:
{food}

Provide:
- Estimated calories
- Protein
- Fat
- Carbohydrates
- Health suggestion

Keep it simple and structured.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"Error: {result}"