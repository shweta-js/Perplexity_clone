
# Mini Perplexity Clone

A simple **Perplexity-style question-answering system** using **multi-agent architecture** with Groq LLM and Wikipedia. This project demonstrates a **retrieval-augmented generation (RAG)** pipeline where multiple agents collaborate to fetch and summarize information.

---

## 🚀 Features

- **Query Agent**: Breaks the user's question into concise subqueries for retrieval.
- **Retriever Agent**: Fetches relevant information from Wikipedia for each subquery.
- **Summarizer Agent**: Combines the retrieved summaries and generates a concise, human-readable final answer using Groq.
- **End-to-End Pipeline**: Enter a question, and get a complete answer in a Perplexity AI style.
- **Modular Architecture**: Each agent is independent, allowing easy experimentation and upgrades.

---

## 📦 Tech Stack

- Python 3.9+  
- [LangChain Community](https://github.com/hwchase17/langchain) + [LangChain-Groq](https://pypi.org/project/langchain-groq/)  
- Groq LLM (`ChatGroq`)  
- Wikipedia API (`wikipedia` Python library)  
- dotenv (`python-dotenv`) for environment variable management  

---

## ⚙️ Installation

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd Perplexity_clone
````

2. **Create and activate a virtual environment**

```bash
python -m venv lang_env
# Windows
.\lang_env\Scripts\activate
# Mac/Linux
source lang_env/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
# If you don't have requirements.txt, manually:
pip install langchain langchain-groq langchain-community wikipedia python-dotenv
```

4. **Set your Groq API key**

Create a `.env` file in the root directory:

```
GROQ_API_KEY=your_groq_api_key_here
```

---

## 📝 Usage

Run the pipeline:

```bash
python perplexity_clone.py
```

**Example:**

```
Enter your question: Explain CRISPR in gene editing.
Sub-queries generated: ['Explain CRISPR in gene editing.']
Retrieved documents:
- CRISPR (https://en.wikipedia.org/wiki/CRISPR)
Final Answer:
CRISPR is a gene-editing technology that allows scientists to modify DNA precisely...
```

---

## 📂 Project Structure

```
Perplexity_clone/
│
├─ query_agent.py          # Generates subqueries from user input
├─ retriever_agent.py      # Retrieves documents from Wikipedia
├─ summarizer_agent.py     # Summarizes retrieved content using Groq LLM
├─ perplexity_clone.py     # Main pipeline connecting all agents
├─ .env                    # Stores Groq API key
├─ README.md
```

---

## ⚡ Next Steps / Enhancements

* Add multi-source retrieval (PDFs, local docs, or more APIs)
* Add citation numbers in the final answer
* Integrate a simple web interface using Streamlit or Gradio
* Add conversation memory for follow-up questions

---

## 🔑 Notes

* This project is intended for **learning and demonstration purposes**.
* Wikipedia is used as the primary knowledge source.
* Groq API key is required to run the summarizer agent.


