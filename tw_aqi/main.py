import sys
import logging
from .agent import agent

def main():
    logging.basicConfig(level=logging.ERROR)
    print("🇹🇼 Taiwan AQI Agent CLI (Type 'quit' to exit)")
    print("---------------------------------------------")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            break
            
        try:
            response = agent.run(user_input)
            print(f"Bot: {response.text}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
