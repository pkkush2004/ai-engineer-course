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
# 3 prompt
prompt1="hi"
prompt2="explain time travel "
prompt3="Write a 1000 word essay on machine learning"
promts=[prompt1,prompt2,prompt3]
for prompt in promts:
  message={
  "role":role,
  "content":prompt
  }
  messages=[message]
  response=client.chat.completions.create(model=model,messages=messages,max_tokens=100)
  usage=response.usage
  print(f"Prompt :{prompt} --> your tokens : {usage.prompt_tokens} completio_tokens: {usage.completion_tokens} total tokens:{usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")
# prompt="Do you know the "
# # message me role and content.
# message={
#   "role":role,
#   "content":prompt
#   }

# response=client.chat.completions.create(model=model,messages=messages)
# print(response.choices[0].message.content)