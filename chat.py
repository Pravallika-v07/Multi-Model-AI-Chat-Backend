
from provider import generate


class Conversation:
    """Stores a separate conversation with a maximum of five turns."""

    def __init__(self, name):
        self.name = name
        self.history = []

    def add_turn(self, user_message, assistant_message):
        self.history.append({
            "user": user_message,
            "assistant": assistant_message
        })

        # Keep only the latest five turns
        self.history = self.history[-5:]


def chat_once(message, provider="mock"):
    """Return a normalized response or a readable error."""

    try:
        result = generate(message, provider)

        return {
            "ok": True,
            "mode": result["mode"],
            "text": result["text"]
        }

    except Exception as error:
        return {
            "ok": False,
            "mode": provider,
            "text": f"Error: {error}"
        }


def main():
    print("=== Multi-Model AI Chat Backend ===")
    print("Available providers: mock, openai, gemini")

    provider = input("Choose a provider [mock]: ").strip().lower()
    if not provider:
        provider = "mock"

    if provider not in ("mock", "openai", "gemini"):
        print("Unknown provider. Choose mock, openai, or gemini.")
        return

    conversation = Conversation("main")

    print(f"\nProvider selected: {provider}")
    print("Type a message. Enter 'exit' to quit.")

    while True:
        try:
            message = input("\nYou: ")

        except (EOFError, KeyboardInterrupt):
            print("\nChat ended.")
            break

        if message.strip().lower() == "exit":
            print("Chat ended. Goodbye!")
            break

        response = chat_once(message, provider)

        if response["ok"]:
            print(f"Assistant ({response['mode']}): {response['text']}")

            conversation.add_turn(message, response["text"])
        else:
            print(response["text"])

    print(f"Conversation turns stored: {len(conversation.history)}")


if __name__ == "__main__":
    main()
