# 🧠 Hermes Agent Skill: Antigravity Self-Evolution

**The Ultimate Autonomous Evolution & Global Ontology Integration Skill for Hermes Agent.**

## 🌟 Overview
This plugin transforms the [Hermes Agent](https://github.com/danielmiessler/hermes-agent) from a stateless assistant into an **autonomous learning entity (Global Brain)**. By integrating a local JSON database and a global Port 5050 Long-Term Memory (ASMR/Obsidian Ontology), the agent learns from its past successes and automatically injects optimized workflows into new tasks.

## 🚀 Key Features

1. **Zero-Turn Auto-Recall Hook (`pre_llm_call`)**
   - No need to waste tokens or turns asking the agent to search its memory.
   - As soon as you ask a question, the agent intercepts the prompt, searches the local and global databases, and seamlessly injects the optimal context into the conversation.

2. **Global Ontology Integration (Port 5050)**
   - **Ingest:** When the agent optimizes a workflow, it calls `/ingest` to sync the knowledge to your Obsidian Knowledge Graph and Supabase.
   - **Context Retrieval:** Before answering, it calls `/context` to fetch insights left by other agents (Claude, E4B E2B interns) across the organization.

3. **Fallback-Safe Local Memory**
   - If the Port 5050 server is offline, the system gracefully falls back to `~/.hermes/self_evolution_db.json`.

## 🛠️ Installation

1. Copy this folder into your Hermes `plugins` directory:
   ```bash
   cp -r hermes_agent_skill_antigravity ~/.hermes/plugins/self-evolution
   ```

2. Enable the plugin:
   ```bash
   hermes plugins enable self-evolution
   ```

3. Ensure your Global Memory Server (ASMR/Port 5050) is running for the full ontology experience.

## 📜 Global Constitution
This skill was built in accordance with the Luca Global AI Constitution:
> **Self-Evolution Axiom**: Automatically recall past experiences from the Port 5050 long-term shared memory and Obsidian knowledge graph ontology to continuously self-evolve into the most optimal workflow without human intervention.

---
*Created by Luca's AI Architecture Team (Antigravity & E4B)*
