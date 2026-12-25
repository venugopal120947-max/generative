"""Prompt versions and few-shot examples used by the assignment."""
from main import PROMPT_V1, PROMPT_V2, FEW_SHOT_EXAMPLES

if __name__ == "__main__":
    print("=== PROMPT VERSION 1 ===")
    print(PROMPT_V1)
    print("\n=== PROMPT VERSION 2 ===")
    print(PROMPT_V2)
    print("\n=== THREE FEW-SHOT EXAMPLES ===")
    for number, example in enumerate(FEW_SHOT_EXAMPLES, start=1):
        print(f"\nExample {number}")
        print("Input:", example["message"])
        print("Output:", example["output"])
