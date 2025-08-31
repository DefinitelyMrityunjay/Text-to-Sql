import gradio as gr
from langchain_community.utilities import SQLDatabase
from langchain_experimental.sql import SQLDatabaseChain
from langchain_community.llms import Ollama

db_path = None

def upload_database(db_file):
    global db_path
    db_path = db_file.name
    return f"Database {db_file.name} uploaded successfully!"

def query_sql_db(query):
    if db_path is None:
        return "Please upload an SQLite database file first."
    try:
        input_db = SQLDatabase.from_uri(f"sqlite:///{db_path}")
        ollama_llm = Ollama(model="mistral")
        db_chain = SQLDatabaseChain.from_llm(ollama_llm, input_db, verbose=False)
        result = db_chain.run(query)
        return result
    except Exception as e:
        return f"An error occurred: {str(e)}"

with gr.Blocks() as iface:
    gr.Markdown("# Text-to-SQL")
    gr.Markdown("Upload your SQLite database and then type a question in plain English to get the SQL query result.")

    db_file = gr.File(label="Upload SQLite Database", file_types=[".sqlite", ".db"])
    upload_btn = gr.Button("Upload Database")
    upload_output = gr.Textbox(label="Upload Status")

    query_input = gr.Textbox(label="Enter your query in plain English")
    query_output = gr.Textbox(label="SQL Query Result")
    query_btn = gr.Button("Run Query")

    upload_btn.click(upload_database, inputs=db_file, outputs=upload_output)
    query_btn.click(query_sql_db, inputs=query_input, outputs=query_output)

iface.launch()
