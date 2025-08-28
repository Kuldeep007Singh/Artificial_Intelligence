from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st


load_dotenv()


model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')



#1st prompt->detailed reportr
template1=PromptTemplate(
    template='write a detailed report on {topic}',
    input_variables=['topic']
)

#2nd prompt->summary
template2=PromptTemplate(
    template='Write a 5 line summary on the following text. /bn {text}',
    input_variables=['text']
)


parser=StrOutputParser()

chain=template1 | model | parser |template2 |model |parser
user_input = input("Enter the topic you want to know about: ")
result=chain.invoke({'topic': user_input})
print(result)
