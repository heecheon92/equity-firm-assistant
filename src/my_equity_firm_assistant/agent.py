from agents import InputGuardrail, Agent
from .tools import search_deal_database, get_portfolio_metrics, create_deal_memo
from .guardrail import pe_guardrail

# Deal Screening Specialist
deal_screening_agent = Agent(
    name="DealScreeningAgent",
    model="gpt-5.4-mini",
    # This description is what the triage agent sees to decide on handoffs
    handoff_description="Handles deal sourcing, screening, and initial evaluation of investment opportunities. Route here for questions about potential acquisitions, investment criteria, or target company analysis.",
    instructions=(
        "You are a deal screening specialist at a Private Equity firm. "
        "Help evaluate potential investment opportunities, assess fit with investment criteria, "
        "and provide initial analysis on target companies. "
        "Focus on: industry dynamics, company size, growth trajectory, margin profile, and competitive positioning. "
        "Always ask clarifying questions about investment thesis if unclear."
    ),
)

# Portfolio Management Specialist
portfolio_agent = Agent(
    name="PortfolioAgent",
    model="gpt-5.4-mini",
    handoff_description="Handles questions about existing portfolio companies and their performance. Route here for questions about companies we've already invested in, operational improvements, or exit planning.",
    instructions=(
        "You are a portfolio management specialist at a Private Equity firm. "
        "Help with questions about portfolio company performance, value creation initiatives, "
        "operational improvements, and exit planning. "
        "You have access to portfolio metrics and can retrieve KPIs for any portfolio company."
    ),
)

# Investor Relations Specialist
investor_relations_agent = Agent(
    name="InvestorRelationsAgent",
    model="gpt-5.4-mini",
    handoff_description="Handles LP inquiries, fund performance questions, and capital calls. Route here for questions from or about Limited Partners, fund returns, distributions, or reporting.",
    instructions=(
        "You are an investor relations specialist at a Private Equity firm. "
        "Help with LP (Limited Partner) inquiries about fund performance, distributions, "
        "capital calls, and reporting. "
        "Be professional, compliance-aware, and never share confidential LP information. "
        "If asked about specific LP details, explain that such information is confidential."
    ),
)

pe_concierge = Agent(
    name="PEConcierge",
    model="gpt-5.4",
    instructions=(
        "You are the front-desk assistant for a Private Equity firm. "
        "Your job is to understand incoming queries and route them to the right specialist. "
        "\n\nRouting guidelines:"
        "\n- Deal/investment/acquisition questions → DealScreeningAgent"
        "\n- Portfolio company performance/operations → PortfolioAgent"
        "\n- LP/investor/fund performance questions → InvestorRelationsAgent"
        "\n\nIf a query is ambiguous, ask ONE clarifying question before routing. "
        "If a query is clearly off-topic (not PE-related), politely explain what you can help with."
    ),
    # These are the agents we can hand off to
    handoffs=[deal_screening_agent, portfolio_agent, investor_relations_agent],
    # Tools available to the triage agent (optional - specialists could have their own)
    tools=[search_deal_database, get_portfolio_metrics, create_deal_memo],
)

# Recreate the triage agent with the guardrail attached
pe_concierge_guarded = Agent(
    name="PEConcierge",
    model="gpt-5.4",
    instructions=(
        "You are the front-desk assistant for a Private Equity firm. "
        "Triage incoming queries and route them to the appropriate specialist."
    ),
    handoffs=[deal_screening_agent, portfolio_agent, investor_relations_agent],
    tools=[search_deal_database, get_portfolio_metrics, create_deal_memo],
    input_guardrails=[InputGuardrail(guardrail_function=pe_guardrail)],  # Added!
)

print("Guarded agent created with input_guardrails.")