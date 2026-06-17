from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

load_dotenv()

def main():
    print("welcome to langchain")
    user_input = input(" enter your data")
    
    summary_template = """
    Analyze the following text:
    {user_input}
    provide:
    
    1. A 2-line summary
    2. Key skills (comma-separated)
    3. Tone (professional / casual / technical)
    """
    
    prompt = PromptTemplate(
        input_variables = ["user_input"],
        template = summary_template
        )
    
    llm = ChatOllama(
        temperature = 0,
        model = "llama3"
        )
        
    chain = prompt | llm
    response = chain.invoke({"user_input": user_input})
    
    print("\nResult:\n")
    print(response.content)
    