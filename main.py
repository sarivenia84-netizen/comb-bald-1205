ENTRY_LINE = "Care Comb, $19.99: finally a grooming routine with zero daily maintenance. Limited run — buy now, it's the last comb you'll ever not use."

def write_entry():
    import os
    os.makedirs("/output", exist_ok=True)
    line = ENTRY_LINE.strip()
    assert len(line) <= 200, f"Entry line too long: {len(line)} chars"
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
    print(line)
    print(f"Length: {len(line)}")

if __name__ == "__main__":
    write_entry()