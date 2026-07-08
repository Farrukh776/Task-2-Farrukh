
import os
import argparse
from dotenv import load_dotenv
from groq import Groq

# loads GROQ_API_KEY from a .env file sitting next to this script
load_dotenv()


# platform specific rules we want the model to respect
platform_rules = {
    "linkedin": "Keep it professional, under 150 words, and end with a call to action.",
    "instagram": "Keep it short, punchy, and add 3 to 5 relevant hashtags at the end.",
    "email": "Write it like a short promotional email with a subject line and a clear CTA."
}


def build_prompt(product_name, platform, tone):
    """
    Merges the user's variables into a single instruction template.
    This is the 'dynamic string template' the project asks for.
    """
    platform_key = platform.lower()
    rule = platform_rules.get(platform_key, "Keep it clear and professional.")

    prompt = f"""
You are a professional marketing copywriter.

Write marketing copy for the following product:
Product Name: {product_name}
Target Platform: {platform}
Desired Tone: {tone}

Platform specific instructions: {rule}

Only return the final copy, no explanations before or after it.
"""
    return prompt.strip()


def generate_copy(prompt, temperature, top_p):
    """
    Sends the compiled prompt to the model and returns the generated text.
    Reads the API key from an environment variable so it never has to
    be hardcoded in the script.

    Uses the official groq python package directly, no openai library
    involved. The key is picked up from the .env file via load_dotenv().
    """
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found. Add it to your .env file.")

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=300
    )

    return response.choices[0].message.content.strip()


def main():
    parser = argparse.ArgumentParser(
        description="Generate platform specific marketing copy for a product."
    )
    parser.add_argument("--product", required=True, help="Name of the product")
    parser.add_argument(
        "--platform",
        required=True,
        choices=["LinkedIn", "Instagram", "Email"],
        help="Where this copy will be posted"
    )
    parser.add_argument("--tone", required=True, help="e.g. witty, formal, friendly")
    parser.add_argument("--temperature", type=float, default=0.7, help="0.0 to 1.0")
    parser.add_argument("--top_p", type=float, default=1.0, help="0.0 to 1.0")

    args = parser.parse_args()

    prompt = build_prompt(args.product, args.platform, args.tone)
    print("---- Prompt sent to model ----")
    print(prompt)
    print("-------------------------------\n")

    copy_text = generate_copy(prompt, args.temperature, args.top_p)

    print("---- Generated Copy ----")
    print(copy_text)


if __name__ == "__main__":
    main()
