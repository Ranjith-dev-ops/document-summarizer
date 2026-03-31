



from groq import Groq
import os
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

def read_document(filepath):
    try:
        with open(filepath, "r") as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print("File not found.")
        return None

def summarize(content):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"Summarize this document clearly:\n\n{content}"
            }
        ]
    )
    return response.choices[0].message.content

def ask_question(content, question):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""You are a document assistant.
Use this document to answer the question.

DOCUMENT:
{content}

QUESTION:
{question}"""
            }
        ]
    )
    return response.choices[0].message.content

# main program
filepath = input("Enter the file path: ")
content = read_document(filepath)

if content:
    print("\nSummarizing content...")
    print("_" * 40)
    summary = summarize(content)
    print(summary)
    print("_" * 40)

    print("\nAsk a question about the document!")
    print("Type 'exit' to quit\n")

    while True:
        question = input("Enter your question: ")
        if question.lower() == "exit":
            print("Exiting program, see you next time!")
            break
        answer = ask_question(content, question)  # ✅ outside if block!
        print(f"\nAI: {answer}\n")