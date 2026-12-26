
import os


def generate(prompt, provider="mock"):
    """Generate a normalized response from the selected provider."""

    # 1. Validate the prompt
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    if len(prompt) > 12000:
        raise ValueError("Prompt cannot exceed 12000 characters.")

    # 2. Mock provider: works without internet or API keys
    if provider == "mock":
        return {
            "mode": "mock",
            "text": "Fixed test response (not real AI inference)."
        }

    # 3. OpenAI provider
    elif provider == "openai":
        key = os.environ.get("OPENAI_API_KEY")
        model = os.environ.get("OPENAI_MODEL")

        # Check credentials before importing the SDK or making a request
        if not key or not model:
            raise ValueError(
                "Configure OPENAI_API_KEY and OPENAI_MODEL first."
            )

        from openai import OpenAI

        client = OpenAI(
            api_key=key,
            timeout=30,
            max_retries=1
        )

        result = client.responses.create(
            model=model,
            input=prompt,
            max_output_tokens=400
        )

        text = result.output_text

    # 4. Gemini provider
    elif provider == "gemini":
        key = os.environ.get("GEMINI_API_KEY")
        model = os.environ.get("GEMINI_MODEL")

        if not key or not model:
            raise ValueError(
                "Configure GEMINI_API_KEY and GEMINI_MODEL first."
            )

        from google import genai
        from google.genai import types

        client = genai.Client(
            api_key=key,
            http_options=types.HttpOptions(timeout=30000)
        )

        result = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=400
            )
        )

        text = result.text

    # 5. Reject unknown providers
    else:
        raise ValueError(
            "Unknown provider. Choose mock, openai, or gemini."
        )

    # 6. Ensure the provider returned usable text
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Provider returned no usable text.")

    # 7. Normalize the response
    return {
        "mode": provider,
        "text": text
    }


if __name__ == "__main__":
    selected_provider = os.environ.get("AI_PROVIDER", "mock")

    try:
        response = generate(
            "Explain a token in one sentence.",
            selected_provider
        )
        print(response)

    except Exception as error:
        print(f"Error: {error}")
