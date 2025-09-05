#!/usr/bin/env python3
"""
Test the fixed resume-parser-ai package.

This test verifies that the OpenAI API integration works with the modern API.
"""

import os
import tempfile
import sys

def test_resume_parser_fix():
    """Test that the fixed ResumeParser works with modern OpenAI API."""
    
    try:
        # Import the fixed parser
        from resume_parser.core import ResumeParser
        
        print("✅ Successfully imported ResumeParser")
        
        # Check if API key is available
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            print("❌ OPENAI_API_KEY not set - skipping API test")
            return False
        
        # Initialize parser with gpt-5-nano
        parser = ResumeParser(api_key=api_key, model="gpt-5-nano")
        print("✅ Successfully initialized ResumeParser with gpt-5-nano")
        
        # Create a simple test resume text file to simulate PDF content
        test_resume_text = """
        John Doe
        john.doe@email.com
        (555) 123-4567
        
        Software Engineer with 5 years experience in Python and JavaScript.
        
        WORK EXPERIENCE
        Senior Developer | Tech Corp | 2021-2024
        - Developed web applications using React and Node.js
        - Led team of 3 developers
        
        EDUCATION
        Bachelor of Computer Science | University | 2019
        
        SKILLS
        Python, JavaScript, React, Node.js
        """
        
        # Test the format_text_to_json method directly (simpler test)
        try:
            json_structure = {
                "name": "",
                "email": "",
                "skills": []
            }
            
            result = parser.openai_api.format_text_to_json(test_resume_text, json_structure)
            print("✅ Successfully called format_text_to_json with gpt-5-nano")
            print(f"Result type: {type(result)}")
            
            return True
            
        except Exception as e:
            print(f"❌ API call failed: {e}")
            return False
            
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Fixed Resume Parser AI")
    print("=" * 50)
    
    success = test_resume_parser_fix()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 RESUME-PARSER-AI FIX SUCCESSFUL!")
        print("Package upgraded to modern OpenAI API with gpt-5-nano")
    else:
        print("❌ RESUME-PARSER-AI FIX FAILED")
        print("Additional work needed")
    
    sys.exit(0 if success else 1)