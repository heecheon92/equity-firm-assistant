import os


def setup() -> None:
    from dotenv import load_dotenv

    load_dotenv()
    os.environ.pop("SSLKEYLOGFILE", None)
    assert os.getenv("OPENAI_API_KEY"), "Please set your OPENAI_API_KEY"
    print("API key configured.")
