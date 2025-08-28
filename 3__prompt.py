from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ('system', "You are a helpful {domain} assistant."),
    ('human', "explain {query} in simple terms.")
])
prompt = chat_template.invoke({'domain': 'physics', 'query': 'quantum physics'})
print(prompt)