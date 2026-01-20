from pydantic_ai import Agent

agent = Agent(
    model="openrouter:meta-llama/llama-3.1-8b-instruct",
    system_prompt="Explain backend systems in simple human language."
)
