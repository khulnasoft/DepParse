import sys

def create_parser(language):
    if language == "npm":
        print("Creating npm parser...")
    elif language == "yarn":
        print("Creating yarn parser...")
    elif language == "pip":
        print("Creating pip parser...")
    else:
        print("Unsupported language")
