# summarizer_agent.py


from langchain_groq.chat_models import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize the Groq model
llm = ChatGroq(
    model="llama-3.3-70b-versatile",  # replace with your Groq model
    temperature=0.0,
    max_retries=2,
    api_key=groq_api_key
)

def summarizer_agent(retrieved_docs):
    """
    Takes a list of retrieved documents and generates a concise summary.

    Args:
        retrieved_docs (list of dicts): Each dict contains 'query', 'title', 'summary', 'url'

    Returns:
        str: Final summarized answer
    """
    if not retrieved_docs:
        return "No relevant information found."

    # Build the input for the LLM
    combined_text = ""
    for doc in retrieved_docs:
        combined_text += f"Title: {doc['title']}\nSummary: {doc['summary']}\nURL: {doc['url']}\n\n"

    prompt = f"""
    You are a research assistant. Using the following Wikipedia summaries, generate a concise answer to the user's question. 
    Include any key points, but keep it short and easy to understand.

    Information:
    {combined_text}
    """

    # LLM call
    # response = llm.invoke([("system", "You are a helpful assistant."), ("user", prompt)])
    # final_answer = response["choices"][0]["message"]["content"]
    # LLM call
    response = llm.invoke([("system", "You are a helpful assistant."), ("user", prompt)])
    final_answer = response.content
    return final_answer

# Test the summarizer
if __name__ == "__main__":
    sample_docs = [
        {
            "query": "Explain CRISPR in gene editing.",
            "title": "CRISPR",
            "summary": "CRISPR is a technology that can be used to edit genes...",
            "url": "https://en.wikipedia.org/wiki/CRISPR"
        }
    ]
    answer = summarizer_agent(sample_docs)
    print("Final Answer:\n", answer)
