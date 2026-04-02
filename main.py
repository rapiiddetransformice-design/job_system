from job_core.pipeline import process_offer

if __name__ == "__main__":
    print("Colle ton offre (appuie sur Entrée 2 fois pour valider) :")

    lines = []
    empty_count = 0

    while True:
        line = input()

        if line.strip() == "":
            empty_count += 1
            if empty_count == 2:
                break
        else:
            empty_count = 0

        lines.append(line)

    text = "\n".join(lines)

    result = process_offer(text)

    print("\n--- RESULTAT ---")
    print(result)