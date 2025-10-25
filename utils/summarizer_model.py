import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

class TextSummarizer:
    def __init__(self):
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables.")
        self.llm = ChatGroq(groq_api_key= groq_api_key, model_name="llama-3.1-8b-instant",
                            temperature=0.7,
                            max_tokens= 2048
                            )
        self.prompt = PromptTemplate(
            input_variables=["text"],
            template="Summarize the following text clearly and concisely:\n\n{text}"
        )

    def summarize(self, text: str) -> str:
        chain = self.prompt | self.llm
        result = chain.invoke({"text": text})
        return result.content.strip()
