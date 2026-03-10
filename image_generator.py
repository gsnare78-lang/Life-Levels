from openai import OpenAI
import requests

# Create client
client = OpenAI(api_key="YOUR_API_KEY")

def generate_image(prompt):
    # Ask AI to generate an image
    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    # Get the image URL
    image_url = result.data[0].url
    return image_url


def save_image(image_url, filename="generated_image.png"):
    img_data = requests.get(image_url).content
    with open(filename, "wb") as f:
        f.write(img_data)


# Ask user what image to create
prompt = input("Describe the image you want AI to create: ")

url = generate_image(prompt)
print("Image generated:", url)

save_image(url)

print("Image saved to your computer!")
