from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough 

def build_qa_chain(retriever):
    
    if retriever is None:
        raise ValueError("Retriever couldn't find. Chain is not created.")
    
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

    prompt = ChatPromptTemplate.from_template("""
    There is informations from information base, they called(context).
    Answer the questions with only this.

    In your answer:
    -Don't say same things.
    -Be clear, understandable and write your answers only one paragraph.
    -If there is no informations on files say "There is not a info about that question."
                                              
    Context: {context}
    Question: {question}                                             
    """)

    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    print("QA Chain is created succesfuly.")
    return chain 

def ask(chain, question: str):
    try:
        answer = chain.invoke(question)
        if not answer.strip():
            answer = "There is no information."
        return{"answer": answer}
    
    except Exception as e:
        print(f"Couldn't run the chain: {e}")
        return {"answer": "Something went wrong, try again please."}
    