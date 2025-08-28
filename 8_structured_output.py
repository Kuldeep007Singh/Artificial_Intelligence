from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import JsonOutputParser
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
 
load_dotenv()
model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')

schema = [
    ResponseSchema(name=user_input, description="fact 1 about the topic"),
    ResponseSchema(name=user_input, description="fact 2 about the topic"),
    ResponseSchema(name=user_input, description="fact 3 about the topic"),
]

parser = StructuredOutputParser.from_response_schemas(schema)
template = PromptTemplate(      
    template="give me the details about the topic {format_instructions}",
    input_variables=['topic'],
    partial_variables={"format_instructions": parser.get_format_instructions()}
)

Chain=template | model | parser
user_input = input("Enter the topic you want to know about: ")  
result=Chain.invoke({'topic': user_input})
print(result)