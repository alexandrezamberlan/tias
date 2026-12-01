import os
from dotenv import load_dotenv
from openai import OpenAI
from openai import APIError, AuthenticationError, RateLimitError

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise SystemExit("Defina OPENROUTER_API_KEY no arquivo .env")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

try:
    resposta = client.chat.completions.create(
        model=os.getenv("MODELO", "openai/gpt-4o-mini"),
        messages=[
            {"role": "user", "content": "Explique em duas frases o que é triagem em saúde."}
        ],
    )

    print(resposta.choices[0].message.content)
    print("Tokens usados:", resposta.usage.total_tokens if resposta.usage else "n/d")
except AuthenticationError:
    print("Chave inválida. Confira o OPENROUTER_API_KEY no arquivo .env.")
except RateLimitError:
    print("Limite de uso atingido. Aguarde um pouco e tente de novo.")
except APIError as erro:
    print(f"Erro na API: {erro}")

