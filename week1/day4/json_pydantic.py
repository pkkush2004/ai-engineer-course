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
from pydantic import BaseModel
class Ticket(BaseModel):
  name:str
  email:str
  number:int
schema=Ticket.model_json_schema()
response_format={
  "type":"json_object"
}

system_prompt=f"""
Extract the personal inforamtion and give the data and give a json output {schema}
"""

system_message={
 "role":"system",
 "content":system_prompt
}


txt="hi my name is lUcky maurya and the my email is 859@gamil.com and the my father name is xya, and i want to go to the goa. and the my contact number is 58554"
role="user"
prompt=f"""
i want the personal infromations of this {txt}
"""
message={
  "role":role,
  "content":prompt
}
messages=[system_message,message]
response=client.chat.completions.create(model=model,messages=messages, response_format=response_format)
answer=response.choices[0].message.content
print(answer)

# how to read this for the other code.

import json
raw_data=answer
data_file=json.loads(raw_data)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.number)
