Text-to-SQL with LangChain and Ollama

This project is a Gradio-based web application that allows users to interact with an SQLite database using natural language queries.
It uses the LangChain library together with a locally running LLM via Ollama (for example, Mistral, LLaMA, or CodeLlama) to translate plain English questions into SQL queries and run them on the uploaded database.

Features

Upload an SQLite database file (.sqlite or .db).

Ask questions in natural language and automatically generate SQL.

Runs fully offline with Ollama, no OpenAI API required.

Clean and easy-to-use Gradio interface.

Installation

Clone the repository to your system.

Create a Python virtual environment and activate it.

Install the dependencies listed in requirements.txt.

Install Ollama from the official website.

Pull a model with Ollama (for example, “mistral”).

Running the Application

Make sure Ollama is running in the background.

Start the app with Python.

Open the Gradio link that appears in your terminal.

Usage

Upload an SQLite database file.

Type your query in plain English (for example: “Show me the top five products by revenue”).

The app will display both the generated SQL query and the results.

Example Queries

How many customers are in the database?

Which branch has the highest average ratings?

What is the total revenue by month?

Show the top three selling products.
