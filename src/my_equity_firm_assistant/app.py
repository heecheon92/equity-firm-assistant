from .bootstrap import setup
from agents import RunConfig, Runner, trace
from .agent import pe_concierge

DEFAULT_QUERY = (
    "We're looking at a mid-market healthcare IT company with $30M revenue. "
    "What should we evaluate?"
)


async def run_demo(query: str = DEFAULT_QUERY) -> str:
    run_config = RunConfig(tracing_disabled=True)
    result = await Runner.run(pe_concierge, 
                              query, 
                              run_config=run_config)
    return result.final_output


async def main() -> None:
    setup()
    with trace("PE Deal Inquiry"):
        result = await Runner.run(
            pe_concierge,
            "Draft a follow-up email to a founder after our intro call"
        )
        print(f"Response: {result.final_output[:300]}...")

    # View your trace in the OpenAI dashboard - you'll see the full execution flow:
    # Agent reasoning → Tool calls → Responses → Handoffs (if any)
    print("\n✓ Trace captured! View it at: https://platform.openai.com/traces")
