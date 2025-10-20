# retriever_agent.py

import wikipedia

def retriever_agent(sub_queries, sentences=3):
    """
    Retrieves summaries from Wikipedia for each subquery.

    Args:
        sub_queries (list): List of strings (subqueries)
        sentences (int): Number of sentences to fetch from each Wikipedia page

    Returns:
        list of dicts: Each dict has 'query', 'title', 'summary', 'url'
    """
    retrieved_docs = []

    for query in sub_queries:
        try:
            # Search for the query on Wikipedia
            search_results = wikipedia.search(query)
            if not search_results:
                continue

            # Take the top search result
            top_title = search_results[0]
            summary = wikipedia.summary(top_title, sentences=sentences)
            page = wikipedia.page(top_title)

            retrieved_docs.append({
                "query": query,
                "title": page.title,
                "summary": summary,
                "url": page.url
            })
        except Exception as e:
            print(f"Error retrieving '{query}': {e}")
            continue

    return retrieved_docs

# Test the agent
if __name__ == "__main__":
    sub_queries = ['Explain CRISPR in gene editing.']
    docs = retriever_agent(sub_queries)
    for doc in docs:
        print(f"Title: {doc['title']}")
        print(f"URL: {doc['url']}")
        print(f"Summary: {doc['summary']}\n")
