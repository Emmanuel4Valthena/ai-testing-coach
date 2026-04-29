import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def ask_coach(question: str) -> str:
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"Tu es un coach expert en test logiciel métier. {question}"
            }
        ]
    )
    return message.content[0].text

if __name__ == "__main__":
    reponse = ask_coach("Comment rédiger un bon cas de test fonctionnel ?")
    print(reponse)
