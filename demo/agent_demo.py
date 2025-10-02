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

def pause(message="Press ENTER to continue..."):
    input(f"\n{message}")

class DecideNode(Node):
    def prep(self, shared):
        print("\n" + "="*60)
        print("📍 NODE: DecideNode - prep()")
        print("="*60)
        print("Current State:")
        print(f"  question: {shared['question']}")
        print(f"  context: {shared.get('context', 'No previous research')[:100]}...")
        pause()
        return shared["question"], shared.get("context", "No previous research")

    def exec(self, inputs):
        question, context = inputs
        print("\n" + "="*60)
        print("📍 NODE: DecideNode - exec()")
        print("="*60)
        print("Input from prep():")
        print(f"  question: {question}")
        print(f"  context: {context[:100]}...")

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

        print("\n🤔 Calling LLM with prompt:")
        print("-" * 60)
        print(prompt)
        print("-" * 60)
        pause()

        response = ask_llm(prompt)

        try:
            decision = parse_yaml(response)
        except:
            decision = {"action": "answer"}

        print(f"\nLLM Decision: {decision}")
        pause()
        return decision

    def post(self, shared, prep_res, exec_res):
        print("\n" + "="*60)
        print("📍 NODE: DecideNode - post()")
        print("="*60)
        print(f"Decision: {exec_res['action']}")

        if exec_res["action"] == "search":
            shared["search_query"] = exec_res.get("search_query", shared["question"])
            print(f"🔍 Next: SearchNode")
            print(f"   Query: {shared['search_query']}")
        else:
            print(f"💡 Next: AnswerNode")

        pause()
        return exec_res["action"]

class SearchNode(Node):
    def prep(self, shared):
        print("\n" + "="*60)
        print("📍 NODE: SearchNode - prep()")
        print("="*60)
        print("Current State:")
        print(f"  search_query: {shared['search_query']}")
        pause()
        return shared["search_query"]

    def exec(self, query):
        print("\n" + "="*60)
        print("📍 NODE: SearchNode - exec()")
        print("="*60)
        print(f"Input from prep(): {query}")
        print(f"\n🌐 Searching web...")
        pause()
        results = search_web(query)
        print(f"\nResults (first 200 chars):\n{results[:200]}...")
        pause()
        return results

    def post(self, shared, prep_res, exec_res):
        print("\n" + "="*60)
        print("📍 NODE: SearchNode - post()")
        print("="*60)
        previous = shared.get("context", "")
        shared["context"] = previous + f"\n\nSearch: {prep_res}\nResults: {exec_res}"
        print(f"📚 Updated state with search results")
        print(f"🔄 Next: DecideNode (loop back to decide)")
        pause()
        return "decide"

class AnswerNode(Node):
    def prep(self, shared):
        print("\n" + "="*60)
        print("📍 NODE: AnswerNode - prep()")
        print("="*60)
        print("Current State:")
        print(f"  question: {shared['question']}")
        print(f"  context: {shared.get('context', '')[:200]}...")
        pause()
        return shared["question"], shared.get("context", "")

    def exec(self, inputs):
        question, context = inputs
        print("\n" + "="*60)
        print("📍 NODE: AnswerNode - exec()")
        print("="*60)
        print(f"Input from prep():")
        print(f"  question: {question}")
        print(f"  context: {context[:200]}...")

        prompt = f"""Answer this question using the research provided.
Question: {question}
Research: {context}

Provide a clear, concise answer:"""

        print(f"\n✍️ Calling LLM with prompt:")
        print("-" * 60)
        print(prompt)
        print("-" * 60)
        pause()

        answer = ask_llm(prompt)
        print(f"\nGenerated answer:\n{answer}")
        pause()
        return answer

    def post(self, shared, prep_res, exec_res):
        print("\n" + "="*60)
        print("📍 NODE: AnswerNode - post()")
        print("="*60)
        shared["answer"] = exec_res
        print(f"✅ Saved answer to state")
        print(f"🏁 Returning 'done' - flow will end")
        pause()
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

    print("\n" + "="*60)
    print("🚀 STARTING AGENT FLOW")
    print("="*60)
    print(f"\nInitial State:")
    print(f"  question: {shared['question']}")
    pause()

    flow.run(shared)

    print("\n" + "="*60)
    print("📝 FINAL ANSWER")
    print("="*60)
    print(shared.get("answer", "No answer generated"))
    print("\n" + "="*60)
    print("✅ FLOW COMPLETE")
    print("="*60)

if __name__ == "__main__":
    main()
