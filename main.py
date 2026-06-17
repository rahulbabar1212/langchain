from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
# from langchain_openai import ChatOpenAI  # not needed now

load_dotenv()

def main():
    print("Welcome to LangChain")

    user_input = input("Enter your data: ")

    summary_template = """
    Analyze the following text:
    {user_input}

    Provide:
    1. A 2-line summary
    2. Key skills (comma-separated)
    3. Tone (professional / casual / technical)
    """

    # ✅ FIX 1: correct parameter name
    prompt = PromptTemplate(
        input_variables=["user_input"],   # ❗ was wrong
        template=summary_template
    )

    # ✅ Using local model (Ollama)
    llm = ChatOllama(
        temperature=0,
        model="llama3"
    )

    # ✅ Chain
    chain = prompt | llm

    # ✅ FIX 2: correct key + variable
    response = chain.invoke({"user_input": user_input})

    print("\nResult:\n")
    print(response.content)


if __name__ == "__main__":
    main()