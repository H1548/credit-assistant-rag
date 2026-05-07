from openai import OpenAI
from dotenv import load_dotenv


class Generate():
    def build_context(self, retrieved_chunks: list[dict]) -> str:
        context_parts = []
        for i, chunk in enumerate(retrieved_chunks, start=1):
            context_parts.append(
                f"""
                    SOURCE {i}
                    Document: {chunk["source"]}
                    Page: {chunk["page"]}
                    Text:
                    {chunk["text"]}
                """
            )
        return "\n\n".join(context_parts)

    def generate_answer(self, question:str, context, output_schema, client):

        developer_message = """
        You are a credit research assistant.

        Answer the user's question using only the provided context.

        Rules:
        - Do not invent information.
        - If the context is insufficient, say so.
        - Include source references using the document's name from the 'document' section and page number from the 'page' section.
        - Be concise but specific.
        - Focus on credit risk, financial risk, liquidity, leverage, cash flow, regulation, and business risk where relevant.
        - Return output that matches the schema exactly.
        """
        
        user_message = f"""
        Question:
        {question}

        Context:
        {context}
        """

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=[
                {"role": "developer", "content": developer_message},
                {"role": "user", "content": user_message},
            ],
            temperature= 0, 
            max_output_tokens= 700, 
            text={
                "format": {
                    "type": "json_schema", 
                    "name": "output_schema",
                    "schema": output_schema, 
                    "strict": True
                }
            }
        )
        return response.output_text
