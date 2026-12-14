EXCUSE_LINE = "Running late — my cat fell asleep on my lap and I'm not going to be the one who breaks that contract."

def run():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE_LINE)
    print(EXCUSE_LINE)
    return EXCUSE_LINE

if __name__ == "__main__":
    run()