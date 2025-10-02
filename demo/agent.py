import requests
import yaml
from pocketflow import Flow, Node
from ddgs import DDGS
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("MODEL", "qwen3:32b")

def ask_llm(prompt):
    response = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False, "think": False}
    )
    return response.json()["response"]

def parse_yaml(response):
    yaml_start = response.find('```yaml')
    if yaml_start == -1:
        yaml_start = response.find('```')
    yaml_content = response[yaml_start:].split('```')[1]
    if yaml_content.startswith('yaml'):
        yaml_content = yaml_content[4:]
    return yaml.safe_load(yaml_content.strip())

def search_web(query):
    results = DDGS().text(query, max_results=3)
    return "\n\n".join([
        f"Title: {r['title']}\nSnippet: {r['body']}"
        for r in results
    ])

class DecideNode(Node):
    def prep(self, shared):
        return shared["question"], shared.get("context", "No previous research")

    def exec(self, inputs):
        question, context = inputs
        print(f"\n🤔 Deciding next action...")

        prompt = f"""You are a research assistant.
Question: {question}
Previous Research: {context}

Decide your next action:
- "search" if you need more information (provide search_query)
- "answer" if you have enough information to answer

Respond ONLY with YAML in this exact format:
```yaml
action: search
search_query: your specific search query
```
OR
```yaml
action: answer
```"""

        response = ask_llm(prompt)

        try:
            decision = parse_yaml(response)
        except:
            decision = {"action": "answer"}

        return decision

    def post(self, shared, prep_res, exec_res):
        if exec_res["action"] == "search":
            shared["search_query"] = exec_res.get("search_query", shared["question"])
            print(f"🔍 Will search for: {shared['search_query']}")
        else:
            print(f"💡 Ready to answer")

        return exec_res["action"]

class SearchNode(Node):
    def prep(self, shared):
        return shared["search_query"]

    def exec(self, query):
        print(f"🌐 Searching: {query}")
        return search_web(query)

    def post(self, shared, prep_res, exec_res):
        previous = shared.get("context", "")
        shared["context"] = previous + f"\n\nSearch: {prep_res}\nResults: {exec_res}"
        print(f"📚 Found information")
        return "decide"

class AnswerNode(Node):
    def prep(self, shared):
        return shared["question"], shared.get("context", "")

    def exec(self, inputs):
        question, context = inputs
        print(f"✍️ Generating answer...")

        prompt = f"""Answer this question using the research provided.
Question: {question}
Research: {context}

Provide a clear, concise answer:"""

        return ask_llm(prompt)

    def post(self, shared, prep_res, exec_res):
        shared["answer"] = exec_res
        print(f"✅ Answer complete")
        return "done"

def main():
    question = input("Question (What is the Python GIL?): ").strip()
    if not question:
        question = "What is the Python GIL?"

    decide = DecideNode()
    search = SearchNode()
    answer = AnswerNode()

    decide - "search" >> search
    decide - "answer" >> answer
    search - "decide" >> decide

    flow = Flow(start=decide)

    shared = {"question": question}
    print(f"\nQuestion: {shared['question']}")

    flow.run(shared)

    print(f"\n📝 Final Answer:")
    print(shared.get("answer", "No answer generated"))

if __name__ == "__main__":
    main()
