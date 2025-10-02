---
theme: default
background: https://images.unsplash.com/photo-1677297680113-d508d9d01eee?w=1920
title: Demystifying AI Agents with PocketFlow
info: |
  ## Demystifying AI Agents with PocketFlow
  Learn to build AI agents from scratch - they're just workflows!
class: text-center
drawings:
  persist: false
transition: slide-left
mdc: true
---

<div class="title-container">

# Demystifying AI Agents<br/>with PocketFlow

<p class="subtitle">Building intelligent agents is simpler than you think</p>

</div>

<div class="abs-br m-6 flex gap-2">
  <a href="https://github.com/The-Pocket/PocketFlow" target="_blank" class="slidev-icon-btn">
    <carbon:logo-github />
  </a>
</div>

<style>
.title-container {
  background: rgba(0, 0, 0, 0.3);
  backdrop-filter: blur(10px);
  padding: 3rem 4rem;
  border-radius: 1rem;
  display: inline-block;
  margin: 0 auto;
}

.title-container h1 {
  text-shadow: 2px 2px 8px rgba(0, 0, 0, 0.8);
  margin-bottom: 1rem;
}

.subtitle {
  font-size: 1.5rem;
  text-shadow: 2px 2px 6px rgba(0, 0, 0, 0.8);
  margin-top: 1rem;
  opacity: 0.9;
}
</style>

---
layout: image-right
image: /question.png
---

# The Problem

## Everyone talks about AI agents

But no one can clearly explain what they actually are

---
layout: center
class: text-center
---

# The Truth

<div class="truth-reveal">

## It's Not Magic

<div class="formula">
  <span class="component">Workflows</span>
  <span class="operator">+</span>
  <span class="component">LLM-driven decisions</span>
  <span class="operator">+</span>
  <span class="component">Loops</span>
</div>

</div>

<style>
.truth-reveal h2 {
  font-size: 3rem;
  margin-bottom: 3rem;
  background: linear-gradient(45deg, #4EC5D4 30%, #146b8c 90%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.formula {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.5rem;
  flex-wrap: wrap;
  font-size: 1.5rem;
  margin-top: 2rem;
}

.component {
  background: rgba(78, 197, 212, 0.1);
  border: 2px solid #4EC5D4;
  padding: 1rem 2rem;
  border-radius: 0.5rem;
  font-weight: 600;
  color: #4EC5D4;
  transition: all 0.3s ease;
}

.operator {
  font-size: 2rem;
  font-weight: bold;
  color: #888;
}
</style>

---

# What You'll Learn Tonight

<div class="learning-goals">

<div class="goal-item">
  <div class="goal-icon">🗣️</div>
  <div class="goal-text">A common language for agents & workflows</div>
</div>

<div class="goal-item">
  <div class="goal-icon">🛠️</div>
  <div class="goal-text">They're simple to build</div>
</div>

<div class="goal-item">
  <div class="goal-icon">🔍</div>
  <div class="goal-text">Think in systems</div>
</div>

<div class="goal-item">
  <div class="goal-icon">💡</div>
  <div class="goal-text">Concrete agent ideas</div>
</div>

</div>

<style>
.learning-goals {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-top: 3rem;
  max-width: 900px;
  margin-left: auto;
  margin-right: auto;
}

.goal-item {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: rgba(78, 197, 212, 0.05);
  padding: 1.5rem 2rem;
  border-radius: 1rem;
  border-left: 4px solid #4EC5D4;
  transition: all 0.3s ease;
}

.goal-item:hover {
  background: rgba(78, 197, 212, 0.1);
  transform: translateX(10px);
}

.goal-icon {
  font-size: 2.5rem;
  flex-shrink: 0;
}

.goal-text {
  font-size: 1.3rem;
  font-weight: 500;
  text-align: left;
}
</style>

---
layout: section
---

# The Anatomy of an Agentic Workflow

Let's use a simple analogy: **making a sandwich** 🥪

---

# Component 1: Nodes (The Steps)

**A single action in your workflow**

<div class="node-types">

<div class="node-card senses">
  <div class="node-icon">👀</div>
  <div class="node-title">The Senses</div>
  <div class="node-subtitle">Context Gathering</div>
</div>

<div class="node-card brain">
  <div class="node-icon">🧠</div>
  <div class="node-title">The Brain</div>
  <div class="node-subtitle">Decisions</div>
</div>

<div class="node-card hands">
  <div class="node-icon">✋</div>
  <div class="node-title">The Hands</div>
  <div class="node-subtitle">Actions</div>
</div>

</div>

<style>
.node-types {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 2rem;
  margin-top: 4rem;
  max-width: 1000px;
  margin-left: auto;
  margin-right: auto;
}

.node-card {
  background: rgba(78, 197, 212, 0.05);
  border: 2px solid #4EC5D4;
  border-radius: 1rem;
  padding: 2rem;
  text-align: center;
  transition: all 0.3s ease;
}

.node-card:hover {
  transform: translateY(-10px);
  background: rgba(78, 197, 212, 0.1);
  box-shadow: 0 10px 30px rgba(78, 197, 212, 0.3);
}

.node-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.node-title {
  font-size: 1.8rem;
  font-weight: 700;
  color: #4EC5D4;
  margin-bottom: 0.5rem;
}

.node-subtitle {
  font-size: 1.2rem;
  opacity: 0.8;
}
</style>

---

# Context Gathering (The Senses)

<div class="scenario-container">

<div class="scenario-header">
  <span class="scenario-icon">👀</span>
  <span class="scenario-text">Kid wants a sandwich - what should I make?</span>
</div>

<div class="scenario-section">
  <h3>Gather the information</h3>
  <div class="bullet-list">
    <div class="bullet-item">Check the fridge for ingredients</div>
    <div class="bullet-item">Ask what they want</div>
  </div>
</div>

<div class="scenario-section code-section">
  <h3>In code:</h3>
  <div class="code-examples">
    <span class="code-tag">web_search</span>
    <span class="code-tag">read_file</span>
    <span class="code-tag">run_sql</span>
  </div>
</div>

</div>

<style>
.scenario-container {
  max-width: 800px;
  margin: 1rem auto;
}

.scenario-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  background: rgba(78, 197, 212, 0.1);
  padding: 1.2rem 2rem;
  border-radius: 1rem;
  border-left: 4px solid #4EC5D4;
  margin-bottom: 1.5rem;
}

.scenario-icon {
  font-size: 2.5rem;
}

.scenario-text {
  font-size: 1.5rem;
  font-weight: 600;
}

.scenario-section {
  margin-bottom: 1.5rem;
}

.scenario-section h3 {
  color: #4EC5D4;
  margin-bottom: 0.8rem;
  font-size: 1.3rem;
}

.bullet-list {
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
}

.bullet-item {
  background: rgba(78, 197, 212, 0.05);
  padding: 0.8rem 1.5rem;
  border-radius: 0.5rem;
  border-left: 3px solid #4EC5D4;
  font-size: 1.2rem;
}

.code-examples {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.code-tag {
  background: rgba(78, 197, 212, 0.1);
  border: 2px solid #4EC5D4;
  padding: 0.5rem 1.5rem;
  border-radius: 0.5rem;
  font-family: monospace;
  font-size: 1.1rem;
  color: #4EC5D4;
  font-weight: 600;
}
</style>

---

# Decisions (The Brain)

<div class="brain-container">

<div class="brain-header">
  <span class="brain-emoji">🧠</span>
  <span class="brain-text">You look at what you have and decide...</span>
</div>

<div class="brain-grid">
  <div class="decision-card">
    <div class="decision-q">What type of sandwich should I make?</div>
  </div>
  <div class="decision-card">
    <div class="decision-q">Does it need more mustard?</div>
  </div>
  <div class="decision-card">
    <div class="decision-q">Is the sandwich done?</div>
  </div>
</div>

<div class="brain-result">
  <span class="result-arrow">→</span>
  <span class="result-text">Decide which node to go to next</span>
</div>

</div>

<style>
.brain-container {
  max-width: 900px;
  margin: 0.5rem auto;
}

.brain-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: linear-gradient(135deg, rgba(78, 197, 212, 0.2) 0%, rgba(78, 197, 212, 0.05) 100%);
  padding: 1.2rem 2.5rem;
  border-radius: 1rem;
  border: 2px solid #4EC5D4;
  margin-bottom: 1.2rem;
}

.brain-emoji {
  font-size: 3rem;
}

.brain-text {
  font-size: 1.6rem;
  font-weight: 600;
  color: #4EC5D4;
}

.brain-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 0.7rem;
  margin-bottom: 1rem;
}

.decision-card {
  background: rgba(255, 165, 0, 0.1);
  border-left: 4px solid #FFA500;
  border-radius: 0.8rem;
  padding: 0.8rem 2rem;
  transition: all 0.3s ease;
}

.decision-card:hover {
  background: rgba(255, 165, 0, 0.15);
  transform: translateX(10px);
}

.decision-q {
  font-size: 1.3rem;
  font-weight: 500;
  color: #FFA500;
}

.decision-q::before {
  content: "❓ ";
  margin-right: 0.5rem;
}

.brain-result {
  background: rgba(78, 197, 212, 0.1);
  border: 2px solid #4EC5D4;
  border-radius: 1rem;
  padding: 1rem 2rem;
  display: flex;
  align-items: center;
  gap: 1rem;
}

.result-arrow {
  font-size: 2rem;
  color: #4EC5D4;
  font-weight: bold;
}

.result-text {
  font-size: 1.4rem;
  font-weight: 600;
  color: #4EC5D4;
}
</style>

---

# Actions (The Hands)

<div class="hands-container">

<div class="hands-header">
  <span class="hands-emoji">✋</span>
  <span class="hands-text">Put the ingredients together</span>
</div>

<div class="hands-grid">
  <div class="action-card">
    <div class="action-icon">🔪</div>
    <div class="action-text">Spread the mustard</div>
  </div>
  <div class="action-card">
    <div class="action-icon">🥪</div>
    <div class="action-text">Add the turkey</div>
  </div>
  <div class="action-card">
    <div class="action-icon">✂️</div>
    <div class="action-text">Cut in half</div>
  </div>
</div>

<div class="hands-code">
  <div class="hands-code-tags">
    <span class="hands-tag">send_email</span>
    <span class="hands-tag">save_file</span>
    <span class="hands-tag">update_db</span>
  </div>
</div>

</div>

<style>
.hands-container {
  max-width: 900px;
  margin: 0.5rem auto;
}

.hands-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: linear-gradient(135deg, rgba(78, 197, 212, 0.2) 0%, rgba(78, 197, 212, 0.05) 100%);
  padding: 1.2rem 2.5rem;
  border-radius: 1rem;
  border: 2px solid #4EC5D4;
  margin-bottom: 1.2rem;
}

.hands-emoji {
  font-size: 3rem;
}

.hands-text {
  font-size: 1.6rem;
  font-weight: 600;
  color: #4EC5D4;
}

.hands-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1rem;
}

.action-card {
  background: rgba(144, 238, 144, 0.1);
  border: 2px solid #90EE90;
  border-radius: 1rem;
  padding: 1.5rem 1rem;
  text-align: center;
  transition: all 0.3s ease;
}

.action-card:hover {
  background: rgba(144, 238, 144, 0.2);
  transform: translateY(-5px);
}

.action-icon {
  font-size: 2.5rem;
  margin-bottom: 0.5rem;
}

.action-text {
  font-size: 1.1rem;
  font-weight: 500;
  color: #90EE90;
}

.hands-code {
  background: rgba(78, 197, 212, 0.05);
  border-radius: 1rem;
  padding: 1rem 2rem;
}

.hands-code-tags {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
  justify-content: center;
}

.hands-tag {
  background: rgba(78, 197, 212, 0.15);
  border: 2px solid #4EC5D4;
  padding: 0.6rem 1.5rem;
  border-radius: 0.5rem;
  font-family: monospace;
  font-size: 1.1rem;
  color: #4EC5D4;
  font-weight: 700;
}
</style>

---

# Component 2: State (The Memory)

<div class="state-container">

<div class="state-header">
  <span class="state-emoji">🧠💾</span>
  <span class="state-text">The cutting board where the sandwich is being built</span>
</div>

<div class="state-purpose">
  <div class="purpose-label">How the agent "remembers"</div>
  <div class="purpose-text">Shared object that persists between nodes</div>
</div>

<div class="state-code">
```python
state = {
    "user_question": "What is the Python GIL?",
    "search_results": [...],
    "answer": None
}
```
</div>

</div>

<style>
.state-container {
  max-width: 900px;
  margin: 1rem auto;
}

.state-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: linear-gradient(135deg, rgba(147, 112, 219, 0.2) 0%, rgba(147, 112, 219, 0.05) 100%);
  padding: 1.5rem 2.5rem;
  border-radius: 1rem;
  border: 2px solid #9370DB;
  margin-bottom: 1.5rem;
}

.state-emoji {
  font-size: 3rem;
}

.state-text {
  font-size: 1.6rem;
  font-weight: 600;
  color: #9370DB;
}

.state-purpose {
  background: rgba(147, 112, 219, 0.1);
  border-left: 4px solid #9370DB;
  border-radius: 0.8rem;
  padding: 1.2rem 2rem;
  margin-bottom: 1.5rem;
}

.purpose-label {
  font-size: 1.4rem;
  font-weight: 700;
  color: #9370DB;
  margin-bottom: 0.5rem;
}

.purpose-text {
  font-size: 1.2rem;
  opacity: 0.9;
}

.state-code {
  background: rgba(0, 0, 0, 0.3);
  border-radius: 1rem;
  padding: 1rem;
}
</style>

---

# Component 3: Edges (The Connections)

<div class="edges-container">

<div class="edges-header">
  <span class="edges-emoji">🔗</span>
  <span class="edges-text">How we move through the workflow</span>
</div>

<div class="edges-explain">
  <div class="edges-label">Define which nodes can connect to which</div>
</div>

<div class="edges-example">
  <div class="edge-flow">
    <div class="flow-node">Spread mustard</div>
    <div class="flow-arrow">→</div>
    <div class="flow-node">Add turkey</div>
    <div class="flow-arrow">→</div>
    <div class="flow-node">Cut in half</div>
  </div>
</div>

<div class="edges-result">
  <span class="result-icon">✨</span>
  <span class="result-text">Creates the flow of execution</span>
</div>

</div>

<style>
.edges-container {
  max-width: 1000px;
  margin: 0.5rem auto;
}

.edges-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: linear-gradient(135deg, rgba(255, 215, 0, 0.2) 0%, rgba(255, 215, 0, 0.05) 100%);
  padding: 1rem 2rem;
  border-radius: 1rem;
  border: 2px solid #FFD700;
  margin-bottom: 1rem;
}

.edges-emoji {
  font-size: 2.5rem;
}

.edges-text {
  font-size: 1.5rem;
  font-weight: 600;
  color: #FFD700;
}

.edges-explain {
  background: rgba(255, 215, 0, 0.1);
  border-left: 4px solid #FFD700;
  border-radius: 0.8rem;
  padding: 1rem 2rem;
  margin-bottom: 1.5rem;
}

.edges-label {
  font-size: 1.2rem;
  font-weight: 600;
  color: #FFD700;
}

.edges-example {
  background: rgba(0, 0, 0, 0.2);
  border-radius: 1rem;
  padding: 1.5rem 2rem;
  margin-bottom: 1rem;
}

.edge-flow {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.2rem;
  flex-wrap: wrap;
}

.flow-node {
  background: rgba(78, 197, 212, 0.2);
  border: 2px solid #4EC5D4;
  padding: 0.8rem 1.3rem;
  border-radius: 0.8rem;
  font-size: 1.1rem;
  font-weight: 600;
  color: #4EC5D4;
}

.flow-arrow {
  font-size: 1.8rem;
  font-weight: bold;
  color: #FFD700;
}

.edges-result {
  background: rgba(255, 215, 0, 0.1);
  border: 2px solid #FFD700;
  border-radius: 1rem;
  padding: 0.9rem 2rem;
  display: flex;
  align-items: center;
  gap: 1rem;
}

.result-icon {
  font-size: 1.8rem;
}

.result-text {
  font-size: 1.3rem;
  font-weight: 600;
  color: #FFD700;
}
</style>

---
layout: section
---

# Putting It Together:<br/>How an Agent Thinks

---

# The Golden Rule: One Job Per Node

<div class="problem-container">

<div class="problem-header">
  <span class="problem-emoji">⚠️</span>
  <span class="problem-text">The Problem</span>
</div>

<div class="problem-content">
  <div class="problem-statement">LLMs (and people) get confused by complex, multi-part instructions</div>

  <div class="problem-example">
    <div class="bad-example">
      <span class="example-icon">❌</span>
      <span class="example-text">research_and_summarize_and_draft_report</span>
    </div>
  </div>
</div>

</div>

<style>
.problem-container {
  max-width: 900px;
  margin: 1rem auto;
}

.problem-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: linear-gradient(135deg, rgba(255, 69, 58, 0.2) 0%, rgba(255, 69, 58, 0.05) 100%);
  padding: 1.2rem 2.5rem;
  border-radius: 1rem;
  border: 2px solid #FF453A;
  margin-bottom: 1.5rem;
}

.problem-emoji {
  font-size: 2.5rem;
}

.problem-text {
  font-size: 1.8rem;
  font-weight: 700;
  color: #FF453A;
}

.problem-content {
  text-align: center;
}

.problem-statement {
  font-size: 1.4rem;
  margin-bottom: 2rem;
  line-height: 1.6;
}

.problem-example {
  display: flex;
  justify-content: center;
}

.bad-example {
  background: rgba(255, 69, 58, 0.1);
  border: 2px solid #FF453A;
  border-radius: 1rem;
  padding: 1.2rem 2rem;
  display: flex;
  align-items: center;
  gap: 1rem;
}

.example-icon {
  font-size: 1.8rem;
}

.example-text {
  font-family: monospace;
  font-size: 1.2rem;
  color: #FF453A;
  font-weight: 600;
}
</style>

---
layout: center
---

<div class="curve-container">
  <div class="curve-image-wrapper">
    <img src="/complexity_curve.webp" alt="Success Rate vs Task Complexity" class="curve-image" />
  </div>
  <div class="curve-insight">As complexity increases, success rate drops dramatically</div>
</div>

<style>
.curve-container {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 3rem;
  max-width: 1200px;
  margin: 0 auto;
}

.curve-image-wrapper {
  flex: 1;
  display: flex;
  justify-content: center;
}

.curve-image {
  width: 100%;
  max-width: 550px;
  max-height: 450px;
  height: auto;
  background: white;
  padding: 2rem;
  border-radius: 1rem;
  object-fit: contain;
}

.curve-insight {
  flex: 0 0 auto;
  max-width: 400px;
  font-size: 1.4rem;
  font-weight: 600;
  color: #4EC5D4;
  background: rgba(78, 197, 212, 0.1);
  padding: 1.5rem 2rem;
  border-radius: 1rem;
  border: 2px solid #4EC5D4;
  text-align: left;
}
</style>

---

# The Solution

<div class="solution-container">

<div class="solution-header">
<span class="solution-emoji">✅</span>
<span class="solution-text">Break It Down</span>
</div>

<div class="solution-statement">Break down the workflow into smaller, focused nodes</div>

<div class="solution-comparison">
<div class="comparison-bad">
<div class="comparison-label bad-label">❌ Complex</div>
<div class="comparison-code">research_and_summarize_and_draft_report</div>
</div>

<div class="comparison-good">
<div class="comparison-label good-label">✅ Simple</div>
<div class="comparison-flow">
<span class="flow-step">search_for_articles</span>
<span class="flow-sep">→</span>
<span class="flow-step">read_url</span>
<span class="flow-sep">→</span>
<span class="flow-step">summarize_text</span>
<span class="flow-sep">→</span>
<span class="flow-step">draft_report_section</span>
</div>
</div>
</div>

</div>


<style>
.solution-container {
  max-width: 1000px;
  margin: 0.5rem auto;
}

.solution-header {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: linear-gradient(135deg, rgba(144, 238, 144, 0.2) 0%, rgba(144, 238, 144, 0.05) 100%);
  padding: 1rem 2.5rem;
  border-radius: 1rem;
  border: 2px solid #90EE90;
  margin-bottom: 1rem;
}

.solution-emoji {
  font-size: 2.5rem;
}

.solution-text {
  font-size: 1.8rem;
  font-weight: 700;
  color: #90EE90;
}

.solution-statement {
  font-size: 1.2rem;
  margin-bottom: 1.2rem;
  text-align: center;
}

.solution-comparison {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.comparison-bad, .comparison-good {
  background: rgba(0, 0, 0, 0.2);
  border-radius: 1rem;
  padding: 1rem 1.2rem;
}

.comparison-label {
  font-size: 1.1rem;
  font-weight: 700;
  margin-bottom: 0.8rem;
}

.bad-label {
  color: #FF453A;
}

.good-label {
  color: #90EE90;
}

.comparison-code {
  font-family: monospace;
  font-size: 1.1rem;
  color: #FF453A;
  padding: 0.8rem;
  background: rgba(255, 69, 58, 0.1);
  border-radius: 0.5rem;
}

.comparison-flow {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  flex-wrap: wrap;
}

.flow-step {
  font-family: monospace;
  font-size: 0.9rem;
  color: #90EE90;
  background: rgba(144, 238, 144, 0.1);
  padding: 0.6rem 1rem;
  border-radius: 0.5rem;
  border: 2px solid #90EE90;
}

.flow-sep {
  font-size: 1.3rem;
  color: #90EE90;
  font-weight: bold;
}
</style>

---

# The Agent Loop

```mermaid {scale: 1.3}
graph LR
    A[Start] --> B{Decider}
    B -->|Action 1| C[Action 1]
    B -->|Action 2| E[Action 2]
    B -->|Complete| D[Complete]
    C --> B
    E --> B

    style A fill:#2a5a6e,stroke:#4EC5D4,stroke-width:3px,color:#fff
    style B fill:#6b5416,stroke:#d4a43e,stroke-width:3px,color:#fff
    style C fill:#2d5a3d,stroke:#66bb77,stroke-width:3px,color:#fff
    style E fill:#2d5a3d,stroke:#66bb77,stroke-width:3px,color:#fff
    style D fill:#2a5a6e,stroke:#4EC5D4,stroke-width:3px,color:#fff
```

---
layout: center
---

# The agent continuously loops:

<div class="loop-steps">

<div class="loop-step">
  <div class="step-number">1</div>
  <div class="step-content">
    <div class="step-title">Read its memory (state)</div>
  </div>
</div>

<div class="loop-step">
  <div class="step-number">2</div>
  <div class="step-content">
    <div class="step-title">Decide what to do</div>
  </div>
</div>

<div class="loop-step">
  <div class="step-number">3</div>
  <div class="step-content">
    <div class="step-title">Do it</div>
  </div>
</div>

<div class="loop-step">
  <div class="step-number">4</div>
  <div class="step-content">
    <div class="step-title">Update its memory</div>
  </div>
</div>

<div class="loop-step">
  <div class="step-number">5</div>
  <div class="step-content">
    <div class="step-title">Repeat until done</div>
  </div>
</div>

</div>

<style>
.loop-steps {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-width: 700px;
  margin: 1rem auto;
}

.loop-step {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  background: rgba(78, 197, 212, 0.05);
  border-left: 4px solid #4EC5D4;
  border-radius: 0.8rem;
  padding: 1rem 1.5rem;
  transition: all 0.3s ease;
}

.loop-step:hover {
  background: rgba(78, 197, 212, 0.1);
  transform: translateX(10px);
}

.step-number {
  font-size: 2rem;
  font-weight: 700;
  color: #4EC5D4;
  min-width: 2.5rem;
  text-align: center;
}

.step-content {
  flex: 1;
}

.step-title {
  font-size: 1.3rem;
  font-weight: 500;
}
</style>

---
layout: section
---

# Let's Build:<br/>Intro to PocketFlow

---

# PocketFlow: ~100 Lines of Python

<div class="pocketflow-intro">

<div class="intro-statement">
  Dense but digestible
</div>

<div class="intro-features">
  <div class="feature-item">Zero dependencies</div>
  <div class="feature-item">Simple structure</div>
  <div class="feature-item">Works with any LLM</div>
</div>

</div>

<style>
.pocketflow-intro {
  max-width: 800px;
  margin: 3rem auto;
  text-align: center;
}

.intro-statement {
  font-size: 2.5rem;
  font-weight: 600;
  color: #4EC5D4;
  margin-bottom: 3rem;
  padding: 2rem;
  background: rgba(78, 197, 212, 0.1);
  border-radius: 1rem;
  border: 2px solid #4EC5D4;
}

.intro-features {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.5rem;
}

.feature-item {
  background: rgba(78, 197, 212, 0.05);
  border-left: 4px solid #4EC5D4;
  border-radius: 0.8rem;
  padding: 1.5rem 1rem;
  font-size: 1.3rem;
  font-weight: 500;
  transition: all 0.3s ease;
}

.feature-item:hover {
  background: rgba(78, 197, 212, 0.1);
  transform: translateY(-5px);
}
</style>

---
layout: center
---

# Live Demo

<div class="demo-content">

<div class="demo-header">
  What could go wrong? 😅
</div>

<div class="demo-description">
  Research agent that decides when to search and when to answer
</div>

</div>

<style>
.demo-content {
  text-align: center;
  max-width: 800px;
  margin: 2rem auto;
}

.demo-header {
  font-size: 2rem;
  font-weight: 600;
  color: #4EC5D4;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: rgba(78, 197, 212, 0.1);
  border: 2px solid #4EC5D4;
  border-radius: 1rem;
}

.demo-description {
  font-size: 1.5rem;
  color: #ddd;
  padding: 1rem;
}
</style>

---

```python
from pocketflow import Flow, Node

class DecideNode(Node):
    def prep(self, shared):
        return shared["question"], shared.get("context", "")

    def exec(self, inputs):
        decision = ask_llm(...)  # LLM decides: "search" or "answer"
        return decision

    def post(self, shared, prep_res, exec_res):
        return exec_res["action"]  # routes to "search" or "answer"

class SearchNode(Node):
    def post(self, shared, prep_res, exec_res):  # search web, update shared["context"]
        return "decide"  # loop back to DecideNode

decide - "search" >> search  # define the graph
decide - "answer" >> answer
search - "decide" >> decide

flow = Flow(start=decide)
flow.run({"question": "What is the GIL?"})
```

---
layout: section
---

# Lessons from the Trenches

---

# Tip 1: Prefer YAML over JSON

### Why?
- Less token-intensive
- More forgiving of syntax errors
- Easier for LLMs to generate

### Pro-Tip
Write a quick parsing function and reuse it

```python
def parse_yaml(response):
    yaml_block = response.split('```yaml')[-1]
    yaml_content = yaml_block.split('```')[0]
    return yaml.safe_load(yaml_content.strip())

# Now reuse it everywhere
decision = parse_yaml(llm_response)
```

---

# Tip 2: Let LLMs Explain Themselves

**YAML supports comments, JSON doesn't**

LLMs produce better results when they can "think out loud"

```yaml
# Add comments explaining your reasoning
action: search
reason: Need more context about XYZ
search_query: Python GIL implementation details
```

<div class="mt-4">

Pro tip: Explicitly ask for reasoning in your prompts

</div>

---

# Tip 3: The Power of Local LLMs

### Why use them?
- **Speed:** No API round-trips
- **Privacy:** Your data stays local
- **Cost:** Free after initial setup

### How to start?
**Ollama** is a fantastic way to get a model running in minutes

```bash
# Install Ollama
curl https://ollama.ai/install.sh | sh

# Run a model
ollama run llama3.2
```

Check the PocketFlow repo for integration instructions!

---

# Tip 4: Be a Scalpel, Not a Multi-Tool

**Fewer choices per node = Better decisions**

```python
# ❌ Bad: Too many options
class DecideNode(Node):
    def exec(self, inputs):
        # 10+ possible actions to choose from
        return ask_llm(prompt,
            actions=["search", "read_file", "send_email",
                     "update_db", "call_api", "analyze", ...])

# ✅ Good: Keep it focused
class DecideNode(Node):
    def exec(self, inputs):
        # Only 2-3 relevant choices
        return ask_llm(prompt,
            actions=["search", "answer"])
```

---
layout: section
---

# You're an Agent Builder!

---
layout: image-right
image: /connected_nodes.jpg
backgroundSize: cover
---

# Recap

You now have the mental model for **thinking in systems**

An agent is just:
- **Nodes** (steps in your workflow)
- **State** (shared memory)
- **Flow** (connecting it all together)

All connected = a workflow

---

# Agent Ideas to Get You Started

<div class="grid grid-cols-2 gap-8 mt-8">

<div>

### Personal Productivity
- Daily standup generator
- Email inbox summarizer
- Meeting notes compiler
- Task prioritizer

</div>

<div>

### Development
- PR review assistant
- Documentation generator
- Test case writer
- Bug report analyzer

</div>

<div>

### Monitoring
- GitHub issue checker
- Website uptime monitor
- Social media mentions
- Competitor analysis

</div>

<div>

### Creative
- Content repurposer
- Social media scheduler
- Research paper summarizer
- Newsletter generator

</div>

</div>

<div class="mt-8 text-center">

**Pro tip:** Build agents to help you build agents! 🤯

</div>

---
layout: center
class: text-center
---

# Questions?

<div class="mt-12">

### Resources

**GitHub:** https://github.com/The-Pocket/PocketFlow

**Docs:** https://the-pocket.github.io/PocketFlow/

</div>

<div class="abs-br m-6 flex gap-2">
  <a href="https://github.com/The-Pocket/PocketFlow" target="_blank" class="slidev-icon-btn">
    <carbon:logo-github />
  </a>
</div>

---
layout: image-right
image: /qr-code.png
backgroundSize: contain
---

# Shameless Plug

Since you made it this far...

<div class="mt-8">

I co-founded **Turbo Labs** where we accelerate outcomes with AI

Using everything we talked about today—and more

</div>

<div class="mt-12">

Need help accelerating your AI journey? Want to nerd out about AI?

**Scan to read about us and get in touch** →

</div>

---
layout: center
class: text-center
---

# Challenge

Start building your first agent today 🚀

<div class="mt-12 text-left max-w-2xl mx-auto">

**1. Identify** a simple, repeated task you do

**2. Draw** the workflow on paper

**3. Implement** each node, one at a time

**4. Connect** them together

</div>

---
layout: image-right
image: /repo_qr.png
backgroundSize: contain
---

# Thank You!

<div class="mt-12">

**Slides & Code:**

Scan to access this presentation and all demo code →

**https://github.com/voglster/pocketflow_talk**

</div>
