import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Get API key
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is not set. Check your .env file.")

# Initialize Groq client
client = Groq(
    api_key=api_key,
)


# Get AI personality from user
personality = input("Choose AI personality: ")


# Store conversation history
messages = [
    {
        "role": "system",
        "content": f"You are an AI assistant. Your personality is {personality}. Respond according to this personality."
    }
]


# Function to communicate with AI
def ask_ai(question):

    # Store user's question
    messages.append({
        "role": "user",
        "content": question
    })

    try:

        # Send request to AI
        chat_completion = client.chat.completions.create(
            messages=messages,
            model="openai/gpt-oss-20b",
        )

        # Extract AI response
        answer = chat_completion.choices[0].message.content

        # Store AI response
        messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except Exception as e:

        print("Something went wrong:", e)

        # Remove the unanswered user message
        messages.pop()

        return None


# Main chatbot loop
print("\nAI Chatbot Started!")
print("Type 'exit' to quit.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("Chatbot closed. Goodbye!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    answer = ask_ai(question)

    if answer is not None:
        print("\nAI:", answer)
        print()