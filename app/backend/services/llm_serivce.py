from llm.generate import Generate
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()


class LLMService():
    def __init__(self):
        self.generate = Generate()
        self.client = OpenAI()
    def generate_response(self, retrieved_chunks, question, output_schema):
        context = self.generate.build_context(retrieved_chunks)
        result = self.generate.generate_answer(question, context, output_schema,self.client)

        return result 