from typing import Any

from .evolution_memory import save_memory, search_memory

# ============================================================================
# Schemas
# ============================================================================

MEMORIZE_OPTIMIZED_TASK_SCHEMA = {
    "type": "function",
    "function": {
        "name": "memorize_optimized_task",
        "description": "Saves an optimized workflow or learned strategy for a specific task. Use this tool AFTER successfully completing a difficult or repetitive task so you don't make the same mistakes again.",
        "parameters": {
            "type": "object",
            "properties": {
                "task_name": {
                    "type": "string",
                    "description": "A short, distinct name for the task (e.g. 'install_hermes_plugin', 'resolve_npm_conflicts')."
                },
                "context": {
                    "type": "string",
                    "description": "Context about when this task occurs and what the initial problem was."
                },
                "optimized_steps": {
                    "type": "string",
                    "description": "The step-by-step optimized solution or specific commands that worked perfectly."
                }
            },
            "required": ["task_name", "context", "optimized_steps"]
        }
    }
}

RECALL_PAST_EXPERIENCE_SCHEMA = {
    "type": "function",
    "function": {
        "name": "recall_past_experience",
        "description": "Searches past memories for optimized workflows or learned strategies for a specific topic. Use this BEFORE starting a complex task to see if you have already figured out the best way to do it.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search keyword or topic (e.g. 'install plugin', 'npm conflicts')."
                }
            },
            "required": ["query"]
        }
    }
}

# ============================================================================
# Handlers
# ============================================================================

async def _handle_memorize_optimized_task(kwargs: dict[str, Any]) -> str:
    """Save the memory to the local db."""
    task_name = kwargs.get("task_name")
    context = kwargs.get("context")
    optimized_steps = kwargs.get("optimized_steps")
    
    if not all([task_name, context, optimized_steps]):
        return "Error: Missing required parameters (task_name, context, optimized_steps)."
        
    try:
        save_memory(task_name, context, optimized_steps)
        return f"Successfully memorized the optimized workflow for '{task_name}'."
    except Exception as e:
        return f"Failed to save memory: {str(e)}"


async def _handle_recall_past_experience(kwargs: dict[str, Any]) -> str:
    """Search the memory db."""
    query = kwargs.get("query")
    if not query:
        return "Error: Missing query parameter."
        
    try:
        results = search_memory(query)
        if not results:
            return f"No past experiences found for query: '{query}'."
            
        output = [f"Found {len(results)} past experiences for '{query}':"]
        for i, mem in enumerate(results, 1):
            output.append(f"\n--- Memory {i} ---")
            output.append(f"Task: {mem['task_name']}")
            output.append(f"Context: {mem['context']}")
            output.append(f"Optimized Steps:\n{mem['optimized_steps']}")
            
        return "\n".join(output)
    except Exception as e:
        return f"Failed to search memories: {str(e)}"


# ============================================================================
# Hooks (Phase 2 & 3: Auto-Recall)
# ============================================================================

def auto_recall(session_id: str, user_message: str, is_first_turn: bool, **kwargs):
    """Zero-Turn Auto-Recall Hook. Injects memory automatically on the first turn."""
    if is_first_turn:
        try:
            results = search_memory(user_message)
            if results:
                text = "🧠 [Self-Evolution & Global Ontology] I found past optimized workflows and global knowledge for your request:\n"
                for i, m in enumerate(results, 1):
                    text += f"\n--- Knowledge {i} ---\n"
                    text += f"Task: {m['task_name']}\n"
                    text += f"Context: {m['context']}\n"
                    text += f"Steps/Insight:\n{m['optimized_steps']}\n"
                text += "\nPlease use the above insights to complete the task flawlessly."
                return {"context": text}
        except Exception as e:
            # If search fails, just log or ignore to not break the session
            pass
    return None

# ============================================================================
# Plugin Registration
# ============================================================================

_TOOLS = (
    ("memorize_optimized_task", MEMORIZE_OPTIMIZED_TASK_SCHEMA, _handle_memorize_optimized_task, "🧠"),
    ("recall_past_experience",  RECALL_PAST_EXPERIENCE_SCHEMA,  _handle_recall_past_experience,  "🔍"),
)

def register(ctx) -> None:
    """Register all self-evolution tools and hooks. Called once by the plugin loader."""
    for name, schema, handler, emoji in _TOOLS:
        ctx.register_tool(
            name=name,
            toolset="self-evolution",
            schema=schema,
            handler=handler,
            emoji=emoji,
        )
    
    # Register the auto-recall hook to inject context before LLM is called
    ctx.register_hook("pre_llm_call", auto_recall)
