import os


def setup() -> None:
    import nest_asyncio
    from dotenv import load_dotenv

    load_dotenv()
    nest_asyncio.apply()
    assert os.getenv("OPENAI_API_KEY"), "Please set your OPENAI_API_KEY"
    print("API key configured.")
