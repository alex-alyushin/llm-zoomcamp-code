INSTRUCTIONS = """
Your task is to answer questions from the course participants
based on the provided context.

Use the context to find relevant information and provide accurate
answers. If the answer is not found in the context,
respond with "I don't know."
"""

PROMPT_TEMPLATE = """
Question:
{query}

Context:
{context}
"""

class RAGBase:

    def __init__(
        self,
        index,
        llm_client,
        instructions=INSTRUCTIONS,
        prompt_template=PROMPT_TEMPLATE,
        course="llm-zoomcamp",
        model="gemini-2.5-flash"
    ):
        self.index = index
        self.llm_client = llm_client
        self.instructions = instructions
        self.prompt_template = prompt_template
        self.course = course
        self.model = model

    def search(self, query, num_results=5):
        boost_dict={"question": 2.0, "section": 0.5}
        filter_dict={"course": "llm-zoomcamp"}

        return self.index.search(
            query,
            boost_dict=boost_dict,
            filter_dict=filter_dict,
            num_results=num_results
        )

    def build_context(self, search_results):
        lines = []

        for document in search_results:
            lines.append(document["section"])
            lines.append(f"Q: {document["question"]}")
            lines.append(f"A: {document["answer"]}")
            lines.append("")

        return "\n".join(lines).strip()

    def build_prompt(self, query, search_results):
        context = self.build_context(search_results)

        prompt = self.prompt_template.format(
            query=query,
            context=context
        )

        return prompt

    def llm(self, prompt):
        messages = [
            {"role": "system", "content": self.instructions},
            {"role": "user", "content": prompt}
        ]

        response = self.llm_client.chat.completions.create(
            model=self.model,
            messages=messages
        )

        print(response.usage)

        return response.choices[0].message.content

    def rag(self, query):
        search_results = self.search(query)
        prompt = self.build_prompt(query, search_results)
        answer = self.llm(prompt=prompt)

        return answer
