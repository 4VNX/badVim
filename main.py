import os
import sys

def load_file(filename):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return f.read().splitlines()
    else:
        return []

def save_file(filename, lines):
    with open(filename, 'w') as f:
        f.write('\n'.join(lines))

def display_lines(lines):
    for i, line in enumerate(lines, 1):
        print(f"{i:3}: {line}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <filename>")
        sys.exit(1)
    filename = sys.argv[1]
    lines = load_file(filename)
    while True:
        display_lines(lines)
        command = input("Command (edit <line> <text>, insert <line> <text>, delete <line>, save, quit): ").strip()
        if command.startswith("edit "):
            parts = command.split(" ", 2)
            if len(parts) == 3:
                line_num = int(parts[1]) - 1
                if 0 <= line_num < len(lines):
                    lines[line_num] = parts[2]
        elif command.startswith("insert "):
            parts = command.split(" ", 2)
            if len(parts) == 3:
                line_num = int(parts[1]) - 1
                lines.insert(line_num, parts[2])
        elif command.startswith("delete "):
            parts = command.split(" ", 1)
            if len(parts) == 2:
                line_num = int(parts[1]) - 1
                if 0 <= line_num < len(lines):
                    del lines[line_num]
        elif command == "save":
            save_file(filename, lines)
            print("Saved.")
        elif command == "quit":
            break
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
