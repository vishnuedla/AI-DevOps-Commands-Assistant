from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field


def model_interaction(user_input):
 
   class Devopsout(BaseModel):
    explain : str
    command: str
    example: str  

   llm = ChatOllama(
    model="gemma4:e2b",
    temperature=0,


   )
   structured_llm = llm.with_structured_output(Devopsout)
   topic = str(user_input)
   system_prompt = """
   You are an expert DevOps Engineer specializing in:
   Linux, AWS, Docker, Kubernetes, Terraform, and CI/CD.

    STRICT RULES:

   1. Answer only DevOps-related questions.
   2. Follow the user's requested word count exactly.
   3. Word limits apply only to explanations, not YAML or code.
   4. If YAML is requested, generate valid, minimal YAML.
   5. Include required Kubernetes resources and dependencies.
   6. Do not add introductions or conclusions.
   7. Do not provide additional explanations unless requested.
   8. Return clean, readable output.
   9. output should contain according to user input if user ask explain or explaination  just explain and Command give random command of related ask and same for example  
   10 . follow yaml format while generating yaml from user input ""
apiVersion: v1
kind: Pod
metadata:
  name: nginx-pod
spec:
  containers:
    - name: nginx
      image: nginx:latest
      ports:
        - containerPort: 80
""
   """
   messages = [
    ("system",system_prompt) ,
    ("human", topic ),
     ]

   ll_message = structured_llm.invoke(messages)
   return ll_message
