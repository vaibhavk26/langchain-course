from dotenv import load_dotenv
import os

load_dotenv()  # take environment variables from .env.


def main():
    print("Hello from langchain-course!")
    print(os.getenv("OPENAI_API_KEY"))
    print(os.getenv("GEMINI_API_KEY"))


if __name__ == "__main__":
    main()
