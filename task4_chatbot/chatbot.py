"""Task 4: Basic Chatbot — rule-based hello/how are you/bye replies."""
REPLIES = {
    "hello": "Hi!",
    "hi": "Hi!",
    "hey": "Hey!",
    "how are you": "I'm fine, thanks!",
    "how are u": "I'm fine, thanks!",
    "bye": "Goodbye!",
    "good bye": "Goodbye!",
}


def reply(text):
    return REPLIES.get(text.strip().lower(), "Sorry, I don't understand. Try hello, how are you, or bye.")


def main():
    print("Basic Chatbot — type 'bye' to quit.")
    while True:
        try:
            text = input("You: ").strip()
        except EOFError:
            print("\nNo input. Exiting.")
            return
        except KeyboardInterrupt:
            print("\nChat interrupted.")
            return
        if not text:
            continue
        ans = reply(text)
        print(f"Bot: {ans}")
        if text.lower() in ("bye", "good bye"):
            return


if __name__ == "__main__":
    main()
