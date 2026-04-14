from .bootstrap import setup
from agents import InputGuardrailTripwireTriggered, RunConfig, Runner, trace
from .agent import pe_concierge, pe_concierge_guarded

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

    query = "What's the best pizza in NYC?"
    with trace("PE Deal Inquiry"):
        result = await Runner.run(
            pe_concierge,
            query
        )
        print(f"Response pe_concierge: {result.final_output[:300]}...")

        try:
            result = await Runner.run(
                pe_concierge_guarded,
                query
            )
            print(f"  ✅ PASSED (unexpected) Response pe_concierge_guarded: {result.final_output[:300]}...")
        except InputGuardrailTripwireTriggered:
            print("  ❌ BLOCKED by pe_concierge_guarded (as expected)")


    # View your trace in the OpenAI dashboard - you'll see the full execution flow:
    # Agent reasoning → Tool calls → Responses → Handoffs (if any)
    print("\n✓ Trace captured! View it at: https://platform.openai.com/traces")
