import os
from config import apikey
from openai import OpenAI

client = OpenAI(api_key=apikey)

response = client.responses.create(
    model="gpt-4o-mini",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)