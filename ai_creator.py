import openai
import requests

# Your API key
openai.api_key = "YOUR_API_KEY"

def generate_text(topic):
    prompt = f"Create an interesting content idea about {topic}"

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )

    return response['choices'][0]['message']['content']


def generate_image(prompt):
    response = openai.Image.create(
        prompt=prompt,
        n=1,
        size="1024x1024"
    )

    return response['data'][0]['url']


topic = input("Enter content topic: ")

text = generate_text(topic)
print("\nGenerated Content Idea:\n")
print(text)

image = generate_image(topic)
print("\nGenerated Image URL:")
print(image)
