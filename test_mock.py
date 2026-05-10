#!/usr/bin/env python
"""Quick test of mock interview flow."""
from interview.mock import MockInterview
import json

try:
    print("=== Testing Mock Interview Flow ===\n")
    
    mock = MockInterview()
    print("1. Starting mock interview...")
    state = mock.start()
    print(f"   Question: {state['question']}\n")
    
    # Simulate answering
    print("2. Simulating answer...")
    answer = "I'm a final year CS student with backend experience using Python and databases"
    result = mock.handle_answer(state['state'], answer)
    
    print(f"   Reply: {result.get('reply')[:100]}...\n")
    print(f"   Analysis keys: {list(result.get('analysis', {}).keys())}")
    print(f"   Analysis: {result.get('analysis')}\n")
    
    print("✅ Mock interview flow works!")
    
except Exception as e:
    import traceback
    print(f"❌ Error: {str(e)}")
    print(traceback.format_exc())
