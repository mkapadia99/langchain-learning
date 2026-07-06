import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

# Set your Gemini API key from environment variable
# Get your free API key from https://aistudio.google.com
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# Create a simple prompt template
prompt = PromptTemplate.from_template("Tell me a fun fact about {topic}.")

# Create the chain using modern syntax (LCEL) with Gemini
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")
chain = (
    {"topic": RunnablePassthrough()} 
    | prompt 
    | llm 
    | StrOutputParser()
)

# Run the chain
result = chain.invoke("Python")
print(f"Result: {result}")
