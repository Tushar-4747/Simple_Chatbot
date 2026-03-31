# Simple Q&A Chatbot using ChatterBot
# Author: Your Name
# Description: Terminal-based chatbot for assignment

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer, ListTrainer

def create_chatbot():
    """
    Create and train the chatbot
    """
    
    # Initialize chatbot
    chatbot = ChatBot(
        'SimpleBot',
        storage_adapter='chatterbot.storage.SQLStorageAdapter',
        database_uri='sqlite:///chatbot_db.sqlite3'
    )

    # Train using English corpus
    corpus_trainer = ChatterBotCorpusTrainer(chatbot)
    corpus_trainer.train("chatterbot.corpus.english")

    # Custom training (Q&A style)
    custom_trainer = ListTrainer(chatbot)
    
    custom_data = [
        "Hello",
        "Hi there!",
        "How are you?",
        "I am doing well, thank you.",
        "What is your name?",
        "I am a simple chatbot.",
        "Good morning",
        "Good morning! How are you doing?",
        "Thank you",
        "You're welcome!",
        "Do you like hats?",
        "Yes, I like hats!"
    ]
    
    custom_trainer.train(custom_data)

    return chatbot


def start_chat(chatbot):
    """
    Start terminal chat loop
    """
    print("Bot: Hello! Type 'exit' to quit.\n")

    while True:
        try:
            user_input = input("You: ")

            if user_input.lower() == 'exit':
                print("Bot: Goodbye!")
                break

            response = chatbot.get_response(user_input)
            print(f"Bot: {response}")

        except (KeyboardInterrupt, EOFError, SystemExit):
            print("\nBot: Exiting... Goodbye!")
            break


if __name__ == "__main__":
    bot = create_chatbot()
    start_chat(bot)