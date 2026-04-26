import sys
import os

# Add plugin path to sys.path to import modules locally
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

try:
    from evolution_memory import search_memory, save_memory
    from __init__ import auto_recall

    print("--- Testing save_memory ---")
    save_memory("Test Ontology", "Testing integration with port 5050", "1. Call API\n2. Get context")
    
    print("\n--- Testing search_memory ---")
    results = search_memory("ontology")
    print(f"Results found: {len(results)}")
    for r in results:
        print(r["task_name"], "-", r["context"])

    print("\n--- Testing auto_recall hook (First Turn) ---")
    context = auto_recall(session_id="test", user_message="Tell me about ontology", is_first_turn=True)
    if context:
        print("Auto-Recall SUCCESS. Context injected:")
        print(context["context"])
    else:
        print("Auto-Recall FAILED or returned None.")
        
    print("\n--- Testing auto_recall hook (Second Turn) ---")
    context_2 = auto_recall(session_id="test", user_message="Tell me about ontology", is_first_turn=False)
    if context_2:
        print("FAIL: Should not inject context on second turn.")
    else:
        print("SUCCESS: Did not inject context on second turn.")

except Exception as e:
    print("Error:", e)
    import traceback
    traceback.print_exc()
