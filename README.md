imp 
┌──────────────────────────────┐
│ 1. Create project            │
│    uv venv                   │
└──────────────┬───────────────┘
               │
               v
┌──────────────────────────────┐
│ 2. Install dependencies      │
│    uv add langchain-openai   │
│    uv add langchain-core     │
│    OR edit pyproject.toml    │
└──────────────┬───────────────┘
               │
               v
┌──────────────────────────────┐
│ 3. Sync environment          │
│    uv sync                   │
│ (installs everything into    │
│  .venv immediately)          │
└──────────────┬───────────────┘
               │
               v
┌──────────────────────────────┐
│ 4. Select correct interpreter │
│    VS Code → .venv           │
└──────────────┬───────────────┘
               │
               v
┌──────────────────────────────┐
│ 5. Run code                  │
│    uv run python main.py     │
└──────────────┬───────────────┘
               │
               v
┌──────────────────────────────┐
│ 6. Everything works ✔       │
└──────────────────────────────┘

from dotenv import load_dotenv

# import os

# load_dotenv()


def main():
    print("Hello from langchain!")


#    print(os.environ.get("OPENAI_API_KEY"))
#    print(os.environ.get("GOOGLE_API_KEY"))

if __name__ == "__main__":
    main()

------------------------
# promptemplates - text input that we give to llm and it provides the output

-----------
langchain workflow

user query---> propt template (format query into structured prompt)-------> language model (gen response) -------->output parser ( parse llm output into structured data)-----> external API tool Call (call externalservice)---->final llm call (process api response)-------->final output


---------

llm = ChatOpenAI(temperature=0, model="gpt-5") [ temp = how randm,creative model response (0-0.3 used for summarization and high value from there is used for out of the box response,poetry) 

chain = summary_prompt_template | llm ( lang expression lang (lcel)- create chains by composing 2 components they format input into prompt string and the llm variable chat open ai obj which takes in an input from string and generates a text) 
runnable interface ( used to generate output of left omponent as an input for right component )
and the result will be  result = chain.invoke({"information": information})

+--------------------+------------------------------+------------------------------+
| Component          | Input Type                   | Output Type                  |
+--------------------+------------------------------+------------------------------+
| PromptTemplate     | dict (variables)             | str (formatted prompt)       |
| Chat Model         | list[BaseMessage] or str     | AIMessage                    |
| LLM                | str                          | str (text completion)        |
| Output Parser      | AIMessage or str             | str / dict / list / object   |
| Retriever          | str (query)                  | List[Document]               |
| Tool               | str or dict (agent input)    | str or dict (result)         |
+--------------------+------------------------------+------------------------------+

----------------------------------------------------------------------------------------------------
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


------------------------
1. Downloaded and installed Ollama from ollama.com

2. Tried command: ollama list → not recognized (PATH issue)

3. Found install location:
   C:\Users\rahul\AppData\Local\Programs\Ollama\

4. Verified directly:
   ollama.exe --version → worked

5. Added Ollama folder to Windows PATH

6. Restarted VS Code / terminal

7. Ran model:
   ollama run llama3 → downloaded model + started server

8. Used LangChain with:
   ChatOllama(model="llama3")

9. Successfully connected Python → Ollama → LLM output

terminal use this model
ollama list
ollama pull gemma3:270m
ollama run gemma3:270m 

------------------------------------
skeleton 
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


# 1. Load environment variables
load_dotenv()


def main():
    # 2. Input data (your raw content)
    input_data = """
    Your raw text, document, or user input goes here
    """

    # 3. Prompt template (instruction + placeholders)
    template = """
    You are an assistant.

    Analyze the following information:
    {input_data}

    Task:
    - Summarize it
    - Extract key points
    """

    # 4. Create PromptTemplate
    prompt = PromptTemplate(
        input_variables=["input_data"],
        template=template
    )

    # 5. Load LLM (model)
    llm = ChatOllama(model="llama3")

    # 6. Build chain (Prompt → Model)
    chain = prompt | llm

    # 7. Run chain (input dict MUST match template variables)
    response = chain.invoke({
        "input_data": input_data
    })

    # 8. Output result
    print(response.content)


# 9. Entry point
if __name__ == "__main__":a
    main()

-----------------
# Integrating langsmith for langchain tracing
LangSmith is a monitoring + debugging tool for LangChain apps.

It helps you:

See prompts sent to LLM
See responses
Debug chains step-by-step
Track performance & latency

pip install langsmith
.env
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_api_key_here
LANGSMITH_PROJECT=ollama-langchain

from dotenv import load_dotenv
load_dotenv()

