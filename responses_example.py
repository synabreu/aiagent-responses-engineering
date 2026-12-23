import os

from openai import OpenAI


def main() -> None:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY before running this example.")

    with OpenAI(api_key=api_key) as client:
        response = client.responses.create(
            model="gpt-5-mini",
            input="Write a one-sentence bedtime story about a robot.",
        )
        print(response.output_text)


if __name__ == "__main__":
    main()
