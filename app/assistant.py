import sys

from dotenv import load_dotenv
from openai import OpenAI

from ingest import load_faq_data, build_index
from metrics import RAGWithMetrics
from db_save import save_conversation

def create_assistant():
    load_dotenv()

    documents = load_faq_data()
    index = build_index(documents)

    openai_client = OpenAI()

    return RAGWithMetrics(
        index=index,
        model="gpt-5.4-mini",
        llm_client=openai_client
    )

if __name__ == "__main__":
    assistant = create_assistant()

    query = "How do I join the course?"
    if len(sys.argv) > 1:
        query = sys.argv[1]

    answer = assistant.rag(query)

    save_conversation(
        assistant.last_call,
        query,
        "llm-zoomcamp"
    )

    print(answer)
