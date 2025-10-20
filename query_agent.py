# query_agent.py


from langchain_groq.chat_models import ChatGroq

from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Retrieve the Groq API key
groq_api_key = os.getenv("GROQ_API_KEY")
# Initialize the ChatGroq model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",  # Replace with the appropriate Groq model name
    temperature=0.0,
    max_retries=2,
    api_key=groq_api_key
)


def query_agent(user_question: str):
    """
    Refines the user's question into a list of subqueries for retrieval.
    """
    prompt_template = """
    You are a research assistant. Break the user's question into 2-3 concise search queries.
    
    User question: "{question}"
    
    Provide the sub-queries as a Python list of strings.
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    formatted_prompt = prompt.format(question=user_question)
    
    response = llm.invoke([("system", "You are a helpful assistant."), ("user", formatted_prompt)])
    
    # Attempt to parse the response into a Python list
    try:
        sub_queries = eval(response["choices"][0]["message"]["content"])
    except:
        sub_queries = [user_question]  # Fallback to the original question if parsing fails
    
    return sub_queries

# Test the query agent
if __name__ == "__main__":
    question = "Explain CRISPR in gene editing."
    print("Sub-queries generated:", query_agent(question))
