import os
import urllib.request
import urllib.error
import json

def chat_with_ai():
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        print("Error: OPENROUTER_API_KEY environment variable is not set.")
        return

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    print("AI Assistant is ready! (Type 'quit' or 'exit' to stop)")
    
    while True:
        try:
            prompt = input("\nYou: ")
            if prompt.lower() in ['quit', 'exit']:
                break
            if not prompt.strip():
                continue
                
            data = {
                "model": "openai/gpt-3.5-turbo", # You can change the model here
                "messages": [{"role": "user", "content": prompt}]
            }
            
            req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers, method="POST")
            
            with urllib.request.urlopen(req) as response:
                result = json.loads(response.read().decode("utf-8"))
                reply = result["choices"][0]["message"]["content"]
                print(f"\nAI: {reply}")
                
        except urllib.error.URLError as e:
            print(f"\nNetwork Error: {e.reason}")
        except Exception as e:
            print(f"\nError: {e}")

if __name__ == "__main__":
    chat_with_ai()