import json

def load_from_file(filename):
    """Load conversation data from a JSON file."""
    with open(filename, 'r') as f:
        return json.load(f)

def run_conversation(data):
    """Run the conversation based on the loaded data."""
    current_branch = "start"
    
    while current_branch in data:
        branch = data[current_branch]
        current_branch = None
        
        for item in branch:
            if isinstance(item, str):
                print(f"\n{item}")
                input("Press Enter...")
                
            if isinstance(item, dict):
                if "choices" in item:
                    print("\nChoices:")
                    for i, choice in enumerate(item["choices"], 1):
                        print(f"{i}. {choice}")
                    
                    while True:
                        try:
                            choice_num = int(input("Choose: "))
                            if 1 <= choice_num <= len(item["choices"]):
                                current_branch = item["branches"][choice_num - 1]
                                break
                            #else:
                            print("Invalid choice!")
                        except ValueError:
                            print("Please enter a number!")
                    break
                
                if "goto" in item:
                    current_branch = item["goto"]
                    break
    
    print("\n--- End ---")

def main():
    """Main function to run the conversation."""
    ldata = input("Please Enter json Filename...\n")
    try:
        data = load_from_file(ldata)
        print(f"Loaded: {ldata}")
    except FileNotFoundError:
        print("Couldn't load file, using default")
        data = load_from_file("sample_conversation.json")
    
    run_conversation(data)

if __name__ == "__main__":
    main()
