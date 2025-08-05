def fetch_input_from_file():
    with open("input.txt", "r") as f:
        return f.read().strip().splitlines()

def is_safe(levels):
    
    if len(levels) < 2:
        return True

    diffs = [levels[i+1] - levels[i] for i in range(len(levels)-1)]

    # Check range and non-zero difference
    if any(abs(d) < 1 or abs(d) > 3 or d == 0 for d in diffs):
        return False

    # Check if all increasing or all decreasing
    if all(d > 0 for d in diffs) or all(d < 0 for d in diffs):
        return True

    return False

def is_safe_or_fixable(levels):
    levels = list(map(int, levels.strip().split()))

    # 1. Try without any removal
    if is_safe(levels):
        return True

    # 2. Try removing each element once
    for i in range(len(levels)):
        modified = levels[:i] + levels[i+1:]
        if is_safe(modified):
            return True

    return False

def main():
    input_lines = fetch_input_from_file()
    safe_count = 0
    for i, line in enumerate(input_lines):
        try:
            if is_safe_or_fixable(line):
                safe_count += 1
        except Exception as e:
            print(f"error {i+1}: {line}")
            print(f"error is: {e}")
  
    print(f"Total Safe flexible Inputs: {safe_count}")

if __name__ == "__main__":
    main()