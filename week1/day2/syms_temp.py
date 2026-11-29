import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
  raise ValueError("API key not found")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
role="user"
prompt="Suggest a name for my clothes brand company."
message_system={
  "role":"system",
  "content":"You are a brand manager who suggests name for my company .name should be in one word not in many word."
}
message={
  "role":role,
  "content":prompt
}
messages=[message_system,message]

# temperature by default is a meaning safe range [0,2]
response=client.chat.completions.create(model=model,messages=messages, temperature=0)
print(response.choices[0].message.content) 