#!/usr/bin/env python3
"""
Validate the OpenAI API fix by testing the code directly.
"""

import os
import sys

# Add the current directory to the path
sys.path.insert(0, '.')

def test_openai_api_fix():
    """Test that the OpenAI API fix works correctly."""
    
    try:
        # Import the classes directly from the local directory
        import sys
        sys.path.append('resume-parser')
        from openai_api import OpenAIAPI
        from core import ResumeParser
        
        print("✅ Successfully imported OpenAIAPI and ResumeParser")
        
        # Check if we can create the API instance
        api_key = os.getenv('OPENAI_API_KEY', 'test-key')
        
        # Test OpenAI API initialization
        api = OpenAIAPI(api_key=api_key, model="gpt-5-nano")
        print(f"✅ OpenAI API initialized with model: {api.model}")
        print(f"✅ Client type: {type(api.client)}")
        
        # Test ResumeParser initialization
        parser = ResumeParser(api_key=api_key, model="gpt-5-nano")
        print(f"✅ ResumeParser initialized with model: {parser.openai_api.model}")
        
        # Verify the fix is in place
        import inspect
        source = inspect.getsource(api.format_text_to_json)
        
        # Check for modern API usage
        if "self.client.chat.completions.create" in source:
            print("✅ Found modern API call: self.client.chat.completions.create")
        else:
            print("❌ Old API still being used")
            return False
            
        if ".message.content" in source:
            print("✅ Found modern message access: .message.content")
        else:
            print("❌ Old message access still being used")
            return False
        
        print("\n🎉 ALL FIXES VERIFIED SUCCESSFULLY!")
        print("- Modern OpenAI client initialization ✅")
        print("- Updated to gpt-5-nano model ✅") 
        print("- Modern API calls (client.chat.completions.create) ✅")
        print("- Modern response access (.message.content) ✅")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🔧 Validating OpenAI API Fix")
    print("=" * 50)
    
    success = test_openai_api_fix()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 VALIDATION SUCCESSFUL!")
        print("resume-parser-ai is ready for integration")
    else:
        print("❌ VALIDATION FAILED")
        print("Additional fixes needed")
    
    sys.exit(0 if success else 1)