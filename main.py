from voice import speak, listen
from conversation import load_conversation, save_conversation
from core.brain import Brain


def format_response(response):
    """Convert agent results into readable text."""

    if isinstance(response, str):
        return response

    if isinstance(response, list):

        messages = []

        for item in response:

            if isinstance(item, dict):
                agent = item.get("agent", "AI")
                result = item.get("result", "")

                messages.append(f"{agent}: {result}")

            else:
                messages.append(str(item))

        return "\n\n".join(messages)

    return str(response)


def main():

    print("=" * 40)
    print("        SureshAI v4")
    print("=" * 40)

    brain = Brain()

    conversation = load_conversation()

    while True:

        mode = input("\nType (t) or Voice (v): ").strip().lower()

        if mode == "v":
            print("Listening...")
            user_input = listen()

        elif mode == "t":
            user_input = input("You: ").strip()

        else:
            print("Please enter only 't' or 'v'.")
            continue

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit", "bye"]:

            save_conversation(conversation)

            print("AI: Goodbye!")
            speak("Goodbye!")

            break

        conversation.append({
            "role": "user",
            "content": user_input
        })

        try:

            response = brain.process(user_input)
            response = format_response(response)

        except Exception as e:

            response = f"Error: {e}"

        conversation.append({
            "role": "assistant",
            "content": response
        })

        save_conversation(conversation)

        print("\nAI:")
        print(response)

        try:
            speak(response)
        except Exception:
            pass


if __name__ == "__main__":
    main()