import requests
from minsearch import Index

def load_faq_data():
    documents = []

    base_url = "https://datatalks.club/faq/"
    docs_url = f"{base_url}json/courses.json"

    response = requests.get(docs_url)
    courses_raw = response.json()

    for course in courses_raw:
        course_url = f"{base_url}{course["path"]}"

        course_response = requests.get(course_url)
        course_response.raise_for_status()
        course_data = course_response.json()

        documents.extend(course_data)

    return documents

def build_index(documents):
    index = Index(
        text_fields=["question", "answer", "section"],
        keyword_fields=["course"]
    )

    index.fit(documents)

    return index
