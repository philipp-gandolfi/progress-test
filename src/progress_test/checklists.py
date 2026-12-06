"""The four checklists behind the rules, from How America Gets Ahead (2026), Tables 1 to 4."""

from __future__ import annotations

JUDGING_MATERIAL_PROGRESS: list[tuple[str, str, str]] = [
    (
        "More room to live?",
        "Real median post-tax income of households",
        "Size, costs and benefits need further examination",
    ),
    (
        "More from our work?",
        "Labor and total factor productivity",
        "Productivity does not show who receives the gains",
    ),
    (
        "Who is gaining?",
        "Incomes across the distribution",
        "Compare consistent measures; account for survey uncertainty",
    ),
    (
        "Can gains continue?",
        "Persistence, income sources and sustainable financing",
        "Requires analysis beyond a single annual statistic",
    ),
]

CHECKING_A_CHANGE: list[tuple[str, str, str]] = [
    (
        "Tools cannot be found",
        "Labeled storage and a reliable shared record",
        "Duplicate purchases; time spent searching",
    ),
    (
        "Late deliveries",
        "Shared, current schedule and clear handovers",
        "Orders delivered as promised; accuracy of the schedule",
    ),
    (
        "Repeated rework",
        "Review causes; improve the process and training",
        "Defects, scrap and returns for comparable work",
    ),
    (
        "Software adds little value",
        "Train users; assign responsibility for data",
        "Useful decisions and results, allowing for full costs",
    ),
]

QUESTIONS_FOR_A_PLACE: list[tuple[str, str]] = [
    ("Product or service", "What is offered, and to whom?"),
    ("Where the work connects", "Which steps happen where, and how do they reach the customer?"),
    ("Capabilities involved", "Which skills, equipment and connections make the offer possible?"),
    (
        "Evidence needed for broader gains",
        "Local value added, verified export receipts, worker earnings and opportunities, "
        "and costs shared by residents or taxpayers",
    ),
]

FIVE_PRIORITIES: list[tuple[str, str, str, str]] = [
    (
        "Build usable skills",
        "Employers with colleges and training providers; workforce funders for public support",
        "Agree on useful tasks and learning pathways; employers invest in training "
        "and workplace organization",
        "Earnings and employment continuity against costs, access and a credible comparison",
    ),
    (
        "Make entry and investment predictable",
        "The permitting authority at the relevant federal, state or local level",
        "Publish requirements, identify a responsible office, coordinate reviews "
        "and explain decisions",
        "Decision times alongside substantive quality, backlog and equal treatment of applicants",
    ),
    (
        "Make infrastructure deliver",
        "Asset owners and operators; relevant regulators and public funders",
        "Identify a bottleneck, compare maintenance and investment options, name delivery "
        "responsibilities and budget for operation",
        "Reliable service against lifecycle cost, resource constraints and stated purpose",
    ),
    (
        "Reach foreign customers",
        "Businesses; trade officials and existing advisers where assistance is justified",
        "Assess demand and delivery capacity; address a specific information "
        "or market-access obstacle",
        "Paid, fulfilled orders and durable customer relationships, with assistance costs "
        "and attribution limits",
    ),
    (
        "Review public support",
        "Elected funders and administering agencies",
        "State the objective, beneficiaries, rationale, costs, responsibilities, review date "
        "and decision criteria",
        "Evidence supporting a documented choice to continue, redesign or stop",
    ),
]


def render() -> str:
    """All four checklists as plain text."""
    out: list[str] = ["1. Judging material progress"]
    for question, measure, limit in JUDGING_MATERIAL_PROGRESS:
        out.append(f"   - {question} Measure: {measure}. Limit: {limit}.")
    out.append("2. Checking whether a change works")
    for problem, change, check in CHECKING_A_CHANGE:
        out.append(f"   - Problem: {problem}. Change: {change}. Check: {check}.")
    out.append("3. Two places, the same practical questions")
    for question, detail in QUESTIONS_FOR_A_PLACE:
        out.append(f"   - {question}: {detail}")
    out.append("4. Five priorities: who acts, where to start and what to judge")
    for priority, who, step, result in FIVE_PRIORITIES:
        out.append(f"   - {priority}. Who: {who}. First step: {step}. Judge: {result}.")
    return "\n".join(out)
