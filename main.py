from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

# Loads environment variables from .env file
# Used to securely store API keys like OPENAI_API_KEY
load_dotenv()


def main():
    # Entry point of the program
    print("Hello from langchain!")

    # Large input text (data source for the LLM)
    # This is the information we want the model to analyze
    information = """Elon Reeve Musk ... (full text here)"""

    # Prompt template defines HOW we ask the model
    # {information} is a placeholder that will be filled dynamically
    summary_template = """
Given the information below about a person:

{information}

1. Write a short summary in 3 sentences.
2. Give 2 interesting facts about the person.
"""

    # PromptTemplate:
    # Converts structured input (dict) → formatted prompt string
    # Example: {"information": "..."} → full prompt text
    prompt = PromptTemplate(
        input_variables=["information"],  # variables expected in template
        template=summary_template,        # actual prompt structure
    )

    # ChatOpenAI:
    # This is the LLM (GPT model wrapper in LangChain)
    # It takes prompt text and returns AI-generated response
    llm = ChatOpenAI(
        temperature=0,  # 0 = deterministic output (less randomness)
        model="gpt-4.1"   # model used for generation
    )

    # LCEL Chain:
    # Combines prompt + model into one pipeline
    # Flow: dict → PromptTemplate → ChatOpenAI → output
    chain = prompt | llm

    # invoke():
    # Runs the chain by passing input data
    # Returns AIMessage (not just string)
    response = chain.invoke({"information": information})

    # Prints final response content (text only)
    print("\n===== RESULT =====\n")
    print(response.content)


# Ensures script runs only when executed directly
# (not when imported into another file)
if __name__ == "__main__":
    main()