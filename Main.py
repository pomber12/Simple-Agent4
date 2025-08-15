import os
from openai import OpenAI

# 1. Set your API Key as an environment variable
# It's safer to store your API key in an environment variable than directly in the code.


# You can also set it directly in the script for simplicity (but not recommended for production)
os.environ["OPENAI_API_KEY"] = ""

# 2. Initialize the OpenAI client
try:
    client = OpenAI()
except Exception as e:
    print(f"Error initializing OpenAI client: {e}")
    print("Please make sure your OPENAI_API_KEY environment variable is set.")
    exit()

def simple_agent(user_prompt):
    """
    A simple function that acts as an agent by communicating with the OpenAI API.
    """
    try:
        print(f"Agent received prompt: '{user_prompt}'")
        
        # 3. Call the chat completions API
        response = client.chat.completions.create(
            model="gpt-4o",  # You can use "gpt-3.5-turbo" for a cheaper model
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Provide concise and clear answers."},
                {"role": "user", "content": user_prompt}
            ]
        )
        
        # 4. Extract and return the agent's response
        agent_response = response.choices[0].message.content
        return agent_response
        
    except Exception as e:
        return f"An error occurred: {e}"

# 5. Test your simple agent
if __name__ == "__main__":
    prompt = "What is the capital of France?"
    response = simple_agent(prompt)
    print("\n--- Agent Response ---")
    print(response)

    print("\n--- Another Test ---")
    prompt2 = "Write a short poem about a rainy day."
    response2 = simple_agent(prompt2)
    print("\n--- Agent Response ---")
    print(response2)