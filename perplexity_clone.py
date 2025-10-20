# perplexity_clone.py

from query_agent import query_agent
from retriever_agent import retriever_agent
from summarizer_agent import summarizer_agent

def main():
    print("Welcome to Mini Perplexity Clone!")
    user_question = input("Enter your question: ")

    # Step 1: Generate sub-queries
    sub_queries = query_agent(user_question)
    print("\nSub-queries generated:", sub_queries)

    # Step 2: Retrieve documents from Wikipedia
    retrieved_docs = retriever_agent(sub_queries)
    print("\nRetrieved documents:")
    for doc in retrieved_docs:
        print(f"- {doc['title']} ({doc['url']})")

    # Step 3: Summarize documents into final answer
    final_answer = summarizer_agent(retrieved_docs)
    print("\nFinal Answer:\n", final_answer)

if __name__ == "__main__":
    main()
