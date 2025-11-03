import os
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import requests


# Example Functions
def maximum(l: list[float]) -> dict:
    """Returns the max value in the list."""
    print(f"Tool Call: maximum(l={l})")
    # TODO: Make API call
    print("maximum function called")
    result = -999999999

    for num in l:
        if result < num:
            result = num

    return {"result": result}  # Dummy response


def minimum(l: list[float]) -> dict:
    """Returns the min value in the list."""
    print(f"Tool Call: minimum(l={l})")
    # TODO: Make API call
    print("minimum function called")
    result = 999999999

    for num in l:
        if result > num:
            result = num

    return {"result": result}  # Dummy response


def total(l: list[float]) -> dict:
    """Returns the total of all values in the list."""
    print(f"Tool Call: total(l={l})")
    # TODO: Make API call
    print("total function called")
    result = 0

    for num in l:
        result += num

    return {"result": result}  # Dummy response

def average(l: list[float]) -> dict:
    """Returns the average of all values in the list."""
    print(f"Tool Call: average(l={l})")
    # TODO: Make API call
    print("average function called")

    if not l:  #empty list
        return {"result": 0}

    t = total(l)
    count = 0

    for num in l:
        count += 1

    return {"result": t["result"] / count}  # Dummy response


def multiplyAll(l: list[float]) -> dict:
    """Returns the result of multiplying all values in list together."""
    print(f"Tool Call: multiplyAll(l={l})")
    # TODO: Make API call
    print("multiplyAll function called")

    if not l:  #empty list
        return {"result": 0}

    result = 1

    for num in l:
        result *= num

    return {"result": result}  # Dummy response




def main():
    print("Starting...")

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    action = input("Would you like to calculate, generate image, or analyze image? (Enter calculate, generate, or analyze): ")

    if action == "calculate":
        prompt = input("Please enter your numbers and explain what calculation you'd like to do (max, min, average, total, multiply all): ")

        config = types.GenerateContentConfig(
        tools=[maximum, minimum, total, average, multiplyAll]
        )
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt],
            config=config,
        )

        print(response.text)


    elif action == "generate":
        prompt=input("Please explain the image you wish to generate: ")

        response = client.models.generate_content(
            model="gemini-2.5-flash-image",
            contents=[prompt],
        )
        for part in response.candidates[0].content.parts:
            if part.text is not None:
                print(part.text)
            elif part.inline_data is not None:
                image = Image.open(BytesIO(part.inline_data.data))
                image.save("generated_image.png")


    elif action == "analyze":
        image_path=input("Please enter the full URL of the image you wish to be analyzed: ")
        image_bytes = requests.get(image_path).content
        image = types.Part.from_bytes(
            data=image_bytes,
            mime_type="image/jpeg",
        )

        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=["What is this image?", image],
        )
        print(response.text)


if __name__ == "__main__":
    main()
