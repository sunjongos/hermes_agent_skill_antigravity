import json
import os
import urllib.request
import urllib.error
from datetime import datetime

# DB File path
DB_FILE = os.path.expanduser("~/.hermes/self_evolution_db.json")
MEMORY_SERVER_URL = "http://localhost:5050"

def _load_db() -> dict:
    if not os.path.exists(DB_FILE):
        return {"memories": []}
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {"memories": []}

def _save_db(data: dict) -> None:
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def _post_to_memory_server(endpoint: str, payload: dict) -> dict:
    """Send a POST request to the global memory server (Port 5050)."""
    try:
        url = f"{MEMORY_SERVER_URL}{endpoint}"
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=3.0) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception as e:
        return {"error": str(e)}

def save_memory(task_name: str, context: str, optimized_steps: str) -> bool:
    """Save an optimized workflow to local JSON and global memory."""
    db = _load_db()
    
    # Check if a memory with the same task_name already exists to update it
    found = False
    for mem in db["memories"]:
        if mem["task_name"].lower() == task_name.lower():
            mem["context"] = context
            mem["optimized_steps"] = optimized_steps
            mem["updated_at"] = datetime.now().isoformat()
            found = True
            break
            
    if not found:
        db["memories"].append({
            "task_name": task_name,
            "context": context,
            "optimized_steps": optimized_steps,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        })
        
    _save_db(db)
    
    # --- PHASE 3: Global Ontology Integration (Port 5050) ---
    global_text = f"Hermes-Self-Evolution: Task '{task_name}' optimized.\nContext: {context}\nSteps: {optimized_steps}"
    _post_to_memory_server("/ingest", {"text": global_text, "agent_id": "Hermes-Evolver"})
    
    return True

def search_memory(query: str) -> list[dict]:
    """Search for relevant memories based on keyword matching locally, and enrich with global context."""
    db = _load_db()
    results = []
    q = query.lower()
    
    # 1. Local Search
    for mem in db["memories"]:
        if q in mem["task_name"].lower() or q in mem["context"].lower() or q in mem["optimized_steps"].lower():
            results.append(mem)
            
    # 2. Global Ontology Search (Port 5050)
    global_res = _post_to_memory_server("/context", {"topic": query, "top_k": 3})
    
    if "result" in global_res and global_res["result"]:
        # Append global context as a special memory item
        results.append({
            "task_name": f"Global Knowledge (Ontology) for '{query}'",
            "context": "ASMR Memory System (Port 5050)",
            "optimized_steps": global_res["result"]
        })
        
    return results
