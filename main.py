from google import genai
from google.genai import types
import config
#Create a function to generate the response
client=genai.Client(api_key=config.API_KEY)
def generate_response(prompt, temperature=0.4):
    try:
        contents=[types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=config_params
        )
        return response.text
    except Exception as e:
        return f"Error: Try again{str(e)}"
category=input("Enter a category(e.g animal, food ...........): ")
question=input(f"Based on {category} ask a realted question")
# print("\n------------ZERO SHOT LEARNING------------\n")
# zero_shot_prompt=f'is {question} a {category}? provide an explanation on each'
# ai_response=generate_response(zero_shot_prompt)
# print("-"*50)
# print(ai_response)
# print("-"*50)
print("\n--------------------ONE SHOT LEARNING--------------------\n")
one_shor_prompt=f"""Answer this{question} in this {category} using this format.
Explain answer format:
Category: cars
Question: What is the FASTEST car
Answer: Aston Martin Valkeyrie
Now you answer in less than 50 words:
category:{category}
question:{question}
Answer:"""
ai_response=generate_response(one_shor_prompt)
print("-"*50)
print(ai_response)
print("-"*50)

