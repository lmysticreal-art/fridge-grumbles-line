import os

ENTRY = "2:07 AM I dimmed my light so Marcus ate his boss's labeled lasagna by hand like a raccoon; fired by noon, he blames me. Worth the hum."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
