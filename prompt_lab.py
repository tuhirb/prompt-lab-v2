"""
Prompt Engineering Lab
======================
Change TOPIC below to test any subject against 5 prompting strategies.
"""

import anthropic
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.columns import Columns
from rich.rule import Rule
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich import box

# ─── CONFIGURE HERE ────────────────────────────────────────────────────────────

TOPIC = "How does the human immune system fight a viral infection?"

MODEL = "claude-sonnet-4-6"

# ─── PROMPTING STRATEGIES ──────────────────────────────────────────────────────

def build_prompts(topic: str) -> list[dict]:
    return [
        {
            "name": "1. Basic",
            "color": "bright_white",
            "description": "Bare question, no framing",
            "messages": [
                {"role": "user", "content": topic}
            ],
        },
        {
            "name": "2. Role + Audience",
            "color": "cyan",
            "description": "Assigns an expert role and targets a specific audience",
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "You are a world-class immunologist explaining concepts to a curious "
                        "14-year-old student with no prior biology knowledge. "
                        f"Please explain: {topic}"
                    ),
                }
            ],
        },
        {
            "name": "3. Chain of Thought",
            "color": "yellow",
            "description": "Asks the model to reason step-by-step before answering",
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Think through this carefully, step by step, before giving your final answer.\n\n"
                        f"Question: {topic}\n\n"
                        "Walk through your reasoning first, then provide a clear summary answer."
                    ),
                }
            ],
        },
        {
            "name": "4. Structured Output",
            "color": "green",
            "description": "Requests a specific markdown structure with defined sections",
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Answer the following question using exactly this structure:\n\n"
                        f"## TL;DR\n(1–2 sentence summary)\n\n"
                        f"## Key Concepts\n(bullet list of 3–5 core ideas)\n\n"
                        f"## Deep Dive\n(2–3 paragraph explanation)\n\n"
                        f"## Common Misconceptions\n(bullet list of 2–3 myths and corrections)\n\n"
                        f"Question: {topic}"
                    ),
                }
            ],
        },
        {
            "name": "5. Few-Shot",
            "color": "magenta",
            "description": "Provides example Q&A pairs to prime the response style",
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Here are examples of how I want questions answered:\n\n"
                        "Q: How does a vaccine work?\n"
                        "A: A vaccine introduces a harmless piece of a pathogen (like a protein or weakened virus) "
                        "so your immune system can learn to recognise and fight it — building memory without causing disease.\n\n"
                        "Q: What is DNA?\n"
                        "A: DNA is a long molecule shaped like a twisted ladder that stores the genetic instructions "
                        "your body uses to build proteins and pass traits to offspring.\n\n"
                        f"Now answer in the same concise, plain-English style:\nQ: {topic}"
                    ),
                }
            ],
        },
    ]


# ─── RUNNER ────────────────────────────────────────────────────────────────────

def run_strategy(client: anthropic.Anthropic, strategy: dict) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=strategy["messages"],
    )
    return response.content[0].text


def render_panel(strategy: dict, result: str) -> Panel:
    color = strategy["color"]
    title = Text(strategy["name"], style=f"bold {color}")
    subtitle = Text(strategy["description"], style=f"dim {color}")

    content = Text(result.strip(), overflow="fold")

    return Panel(
        content,
        title=title,
        subtitle=subtitle,
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2),
        expand=True,
    )


def main():
    console = Console()
    client = anthropic.Anthropic()

    console.print()
    console.print(Rule("[bold]Prompt Engineering Lab[/bold]", style="bold blue"))
    console.print(
        Panel(
            f"[bold yellow]{TOPIC}[/bold yellow]",
            title="[bold]Topic[/bold]",
            border_style="blue",
            box=box.DOUBLE_EDGE,
            padding=(0, 2),
        )
    )
    console.print()

    strategies = build_prompts(TOPIC)
    results = []

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
        transient=True,
    ) as progress:
        for strategy in strategies:
            task = progress.add_task(
                f"[{strategy['color']}]Running {strategy['name']}…", total=None
            )
            text = run_strategy(client, strategy)
            results.append((strategy, text))
            progress.remove_task(task)

    console.print(Rule("[bold]Results[/bold]", style="dim"))
    console.print()

    for strategy, text in results:
        console.print(render_panel(strategy, text))
        console.print()

    console.print(Rule("[bold blue]Done[/bold blue]", style="bold blue"))
    console.print()


if __name__ == "__main__":
    main()
