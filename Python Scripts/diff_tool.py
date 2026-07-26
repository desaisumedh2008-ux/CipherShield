"""
========================================
  DIFF TOOL
  Sumedh's Personal Cybersecurity Project
========================================
Compares two blocks of text or two files to find differences.
"""

import difflib
import os

def compare_text(text1, text2):
    """Compare two multiline strings and return a unified diff."""
    lines1 = text1.splitlines(keepends=True)
    lines2 = text2.splitlines(keepends=True)
    
    diff = difflib.unified_diff(lines1, lines2, fromfile='Text1', tofile='Text2', lineterm='\n')
    return list(diff)

def compare_files(file1, file2):
    """Compare the contents of two files and return a unified diff."""
    if not os.path.isfile(file1):
        return f"[!] Error: File '{file1}' not found."
    if not os.path.isfile(file2):
        return f"[!] Error: File '{file2}' not found."
        
    try:
        with open(file1, 'r', encoding='utf-8') as f1, open(file2, 'r', encoding='utf-8') as f2:
            lines1 = f1.readlines()
            lines2 = f2.readlines()
            
        diff = difflib.unified_diff(lines1, lines2, fromfile=file1, tofile=file2)
        return list(diff)
    except Exception as e:
        return f"[!] Error reading files: {str(e)}"

def print_diff(diff_list):
    """Prints the diff list with basic formatting."""
    if not diff_list:
        print("\n  [+] Texts are identical! No differences found.")
        return
        
    print("\n  Differences Found:")
    print("  " + "-" * 40)
    for line in diff_list:
        if line.startswith('+'):
            print(f"  + {line.strip()}")
        elif line.startswith('-'):
            print(f"  - {line.strip()}")
        elif line.startswith('@'):
            print(f"\n  {line.strip()}")
        else:
            print(f"    {line.strip()}")
    print("  " + "-" * 40)

def display_menu():
    print("\n" + "=" * 50)
    print("    📝 SUMEDH'S DIFF TOOL")
    print("=" * 50)
    print("  [1] Compare Text Strings")
    print("  [2] Compare Files")
    print("  [0] Exit")
    print("=" * 50)

if __name__ == "__main__":
    while True:
        display_menu()
        choice = input("  Choose an option: ").strip()

        if choice == "0":
            print("\n  Goodbye! 📝\n")
            break
        elif choice == "1":
            print("\n  Enter First Text (End input with an empty line):")
            lines1 = []
            while True:
                line = input("  ")
                if not line: break
                lines1.append(line)
            text1 = "\n".join(lines1)
            
            print("\n  Enter Second Text (End input with an empty line):")
            lines2 = []
            while True:
                line = input("  ")
                if not line: break
                lines2.append(line)
            text2 = "\n".join(lines2)
            
            diff = compare_text(text1, text2)
            print_diff(diff)
            
        elif choice == "2":
            file1 = input("  Enter path to first file: ").strip()
            file2 = input("  Enter path to second file: ").strip()
            
            diff = compare_files(file1, file2)
            if isinstance(diff, str):
                print(f"\n  {diff}") # Error message
            else:
                print_diff(diff)
        else:
            print("\n  [!] Invalid choice.")
