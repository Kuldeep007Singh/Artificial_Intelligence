from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()
model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')

parser=JsonOutputParser()
template = PromptTemplate(
    template="Give a me the age name and city of the pfictiional person /n{format_instructions}",
    input_variables=[],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

Chain=template | model | parser
result=Chain.invoke({})
print(result)