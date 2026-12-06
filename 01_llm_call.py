

# Makes an authenticated Anthropic Messages API call through the Python SDK.
# The API key is loaded at runtime from a git-ignored `.env` file. The request
# sends a model, `max_tokens`, and role-tagged messages. The response includes
# content blocks, token usage for cost tracking, and a stop reason indicating
# whether output finished or was truncated. The API is stateless, so the app
# must resend any conversation memory with each request.
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client=Anthropic()
MODEL = "claude-haiku-5-5"

resp=client.messages.create(
    model=MODEL,
    max_tokens=20,
    messages=[{"role":"user","content":"explain a flaky test in 2 sentences"}]

)

print(resp.content[0].text)
print(f"Tokens in:{resp.usage.input_tokens}, out:{resp.usage.output_tokens}")
print("Stop reason:", resp.stop_reason)