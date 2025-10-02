Presentation: Demystifying AI Agents with PocketFlow
1. The Big Idea: Agents Aren't Magic (5 mins)
Hook: Start with a relatable, complex-sounding problem. "Imagine an AI that could prepare your daily stand-up report for you. It reads your git commits, your Slack messages, your Jira tickets, and yesterday's notes to give you a perfect, concise summary of what you did and what's next. Sounds complicated, right?"

Core Message: "Tonight, I'll show you that's not magic. It's just a workflow. AI agents are simply workflows + LLM-driven decisions + loops."

What You'll Learn Tonight:

AI agents aren't nearly as difficult as you think.

You'll leave with the confidence to build your own.

Learn to 'think in systems' to spot automation opportunities everywhere. We'll learn to see the invisible workflows in our daily lives.

I'll give you a few concrete ideas for agents you can build.

Agenda: Briefly outline the talk: The anatomy of an agent, how it thinks, the code (with PocketFlow), and how you can build your own.

2. The Anatomy of an Agentic Workflow (7 mins)
Goal: To establish a shared vocabulary. To make this concrete, let's use a simple analogy: making a sandwich.

Component 1: Nodes (The Steps)

What it is: A single action in your workflow (e.g., get_bread, add_turkey).

Node Types:

Context Gathering (The Senses): web_search, read_file

Decisions (The Brain): The LLM call that chooses the next node.

Actions (The Hands): send_email, save_file

Component 2: State (The Memory)

What it is: The shared object that persists between nodes. Think of the cutting board where the sandwich is being built—that's our state.

Purpose: This is how the agent "remembers" what it has learned and done.

Component 3: Edges (The Connections)

What it is: The path from one node to the next.

The Magic: You, the chef (the LLM), look at the sandwich (the State) and decide the next step: "It looks dry, I'll choose the add_mustard node." The LLM dynamically chooses the next edge.

3. Putting It Together: How an Agent Thinks (8 mins)
The Golden Rule: One Job Per Node

The Problem: LLMs get confused by complex, multi-part instructions.

The Solution: We use our nodes to break down the workflow. Instead of one giant step, we create smaller, focused nodes: search_for_articles, read_url, summarize_text, draft_report_section.

The Agent Loop

Explanation: Now that we have the parts, we can see how they work. The agent continuously loops, reading its memory (state), deciding what to do, doing it, and then updating its memory with the new information.

Visual Diagram: [Goal] -> Initialize [State] -> Loop( Read [State] -> [Decision Node] -> [Action/Context Node] -> Update [State] ) -> [Result]

4. Let's Build: Intro to PocketFlow (15 mins)
The Problem with Big Frameworks: Briefly mention the "magic" and complexity of larger frameworks. "They're powerful, but let's start with the fundamentals."

Introducing PocketFlow: "A ~100 line library that proves our point. It gives us a simple structure for these nodes and a loop to run them in."

Live Coding Demo 1: The Simple Research Agent

Goal: Answer a user's question by searching the web.

User Input Example: "What is the Python Global Interpreter Lock (GIL)?"

Tools to build:

web_search(query): A simple function that searches the web and returns results.

finish(answer): A function that ends the loop and provides the final answer.

How it demonstrates the concept: Shows the LLM making a decision and using a tool to execute it.

5. The Meta-Agent: Your AI Workflow Designer (10 mins)
The Scenario: "Now for the fun part. Let's use an agent to help us build another agent. We'll give it a problem, and it will help us design the workflow and even write the code."

Goal: Take a high-level user problem and break it down into a list of workflow nodes, then generate skeleton Python code.

Live Demo Interaction:

You: "Hey agent, I want a system that checks for new pull requests in my favorite GitHub repo and sends me a summary on Slack."

Agent's Output: Walks through its reasoning, step-by-step, to design the nodes (get_new_pull_requests, summarize_pull_request, etc.).

Show the "Thought Process": Crucially, we'll make the agent print its reasoning. The audience will see why it decides to create each node, making the 'magic' transparent.

Final Action: "Here is the skeleton Python code for those three tools. Just fill in the API logic."

Code Review: Walk through the generated code, reinforcing that it's the same simple pattern, just applied at a higher level.

6. Lessons from the Trenches: Making Agents Reliable (5 mins)
Goal: Share a few hard-won lessons that turn a simple agent into a reliable one. These are the things I wish I knew when I started.

Tip 1: Prefer YAML over JSON for LLM Outputs

Why? It's less token-intensive and more forgiving of syntax errors.

Pro-Tip: The repo includes an ask_llm_yaml helper function that handles this.

Tip 2: The Power of Local LLMs

Why use them? Speed, privacy, and cost.

How to start? Ollama is a fantastic way to get a model running in minutes. The repo has instructions.

Tip 3: Be a Scalpel, Not a Multi-Tool

The Problem: Giving the LLM too many tools at once is a recipe for confusion.

The Solution: Keep the list of available tools at any given step as small and focused as possible.

7. You're an Agent Builder! (5 mins)
Recap: Reiterate the core message: "You now have the mental model for thinking in systems. An agent is just a system of nodes, connected by LLM decisions, sharing a common state."

Call to Action:

Start seeing systems everywhere. Look for the loops and decisions in your daily routines.

When you see a system, you can automate it.

Point to the GitHub repo with code, helpers, and local LLM instructions.

Suggest other agents they could build (e.g., Slack summarizer, GitHub issue checker).

Q&A
