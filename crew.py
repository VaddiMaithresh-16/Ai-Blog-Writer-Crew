"""Blog Writing Crew — CrewAI, 3 agents (strategist -> writer -> editor)."""
import argparse
import os
import re
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from crewai import Agent, Crew, LLM, Process, Task

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "gemini/gemini-2.5-flash")
OUTPUT_DIR = Path("output")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def build_crew(model_name: str) -> Crew:
    llm = LLM(model=model_name, api_key=GEMINI_API_KEY)

    content_strategist = Agent(
        role="Creative Content Strategist",
        goal="Create engaging blog outlines from a topic.",
        backstory="Senior SEO content strategist.",
        verbose=True,
        llm=llm,
    )

    blog_writer = Agent(
        role="Senior Blog Writer",
        goal="Write a publish-ready blog.",
        backstory="Experienced technical blog writer.",
        verbose=True,
        llm=llm,
    )

    editor = Agent(
        role="Editor & Proofreader",
        goal="Review and polish the article.",
        backstory="Meticulous editor.",
        verbose=True,
        llm=llm,
    )

    task_plan = Task(
        description="Create a markdown blog plan for: {blog_topic}. Include title, audience, tone, hook and 5-7 sections.",
        expected_output="Markdown plan.",
        agent=content_strategist,
    )

    task_write = Task(
        description="Using the plan, write a complete markdown blog. Return only the article.",
        expected_output="Markdown blog.",
        agent=blog_writer,
        context=[task_plan],
    )

    task_edit = Task(
        description="Review, improve grammar, flow and readability. Return only the final markdown blog.",
        expected_output="Final markdown blog.",
        agent=editor,
        context=[task_plan, task_write],
    )

    return Crew(
        agents=[content_strategist, blog_writer, editor],
        tasks=[task_plan, task_write, task_edit],
        process=Process.sequential,
        verbose=True,
    )


def slugify(text: str, max_len: int = 50) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:max_len] or "blog"


def main():
    parser = argparse.ArgumentParser(description="CrewAI Blog Writing Crew")
    parser.add_argument("--topic", help="Blog topic")
    parser.add_argument("--model", default=MODEL_NAME, help=f"LLM model id (default: {MODEL_NAME})")
    parser.add_argument("-o", "--output", help="Output file path (default: output/<slug>-<timestamp>.md)")
    args = parser.parse_args()

    if not GEMINI_API_KEY:
        print("Missing GEMINI_API_KEY. Copy .env.example to .env, add key.", file=sys.stderr)
        sys.exit(1)

    topic = args.topic or input("Enter blog topic: ").strip()
    if not topic:
        print("No topic provided.", file=sys.stderr)
        sys.exit(1)

    if args.output:
        output_file = Path(args.output)
    else:
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        output_file = OUTPUT_DIR / f"{slugify(topic)}-{stamp}.md"

    try:
        crew = build_crew(args.model)
        result = crew.kickoff(inputs={"blog_topic": topic})
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(str(result), encoding="utf-8")
        print(f"\nSaved to: {output_file.resolve()}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
