import time
from dataclasses import dataclass, field
from datetime import datetime
from rag_base import RAGBase

@dataclass
class LLMCallRecord:
    prompt: str
    model: str
    instructions: str
    answer: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    response_time: float
    cost: float
    timestamp: datetime = field(default_factory=datetime.now)


class RAGWithMetrics(RAGBase):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.last_call: LLMCallRecord = None

    def llm(self, prompt):
        start_time = time.time()
        response = self._call_llm(prompt)
        response_time = time.time() - start_time
        self._log_response(prompt, response, response_time)

        return response.output_text

    def _call_llm(self, prompt):
        input_messages = [
            {"role": "developer", "content": self.instructions},
            {"role": "user", "content": prompt}
        ]

        response = self.llm_client.responses.create(
            model=self.model,
            input=input_messages
        )

        return response

    def _log_response(self, prompt, response, response_time):
        usage = response.usage

        call_record = LLMCallRecord(
            prompt=prompt,
            model=self.model,
            instructions=self.instructions,
            answer=response.output_text,
            prompt_tokens=usage.input_tokens,
            completion_tokens=usage.output_tokens,
            total_tokens=usage.total_tokens,
            response_time=response_time,
            cost=self._calculate_cost(usage)
        )

        # print(call_record)
        self.last_call = call_record

    def _calculate_cost(self, usage):
        cost = 0

        if "gpt-5.4-mini" in self.model:
            # https://developers.openai.com/api/docs/models/gpt-5.4-mini
            cost = (usage.input_tokens * 0.75 + usage.output_tokens * 4.50) / 1_000_000

        return cost
