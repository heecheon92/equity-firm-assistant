from agents import GuardrailFunctionOutput, Agent, Runner
from pydantic import BaseModel

# Define the guardrail output schema
class PEQueryCheck(BaseModel):
    is_valid: bool
    reasoning: str

# Create a guardrail agent that checks if queries are PE-related
guardrail_agent = Agent(
    name="PE Query Guardrail",
    instructions=(
        "Check if the user is asking a valid question for a Private Equity firm. "
        "Valid topics include: deal screening, portfolio companies, due diligence, "
        "investor relations, fund performance, and M&A activities. "
        "Return is_valid=True for valid PE queries; otherwise False with reasoning."
    ),
    output_type=PEQueryCheck,
)

# Define the guardrail function
async def pe_guardrail(ctx, agent, input_data):
    result = await Runner.run(guardrail_agent, input_data, context=ctx.context)
    final_output = result.final_output_as(PEQueryCheck)
    return GuardrailFunctionOutput(
        output_info=final_output,
        tripwire_triggered=not final_output.is_valid,
    )

print("Guardrail defined: Checks if queries are PE-related")