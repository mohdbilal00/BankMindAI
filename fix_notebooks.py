import json

for nb_file in ['categorize_expenses.ipynb', 'categorize_expenses_with_validation.ipynb']:
    with open(nb_file, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    changed = False
    for cell in nb['cells']:
        if cell.get('cell_type') != 'code':
            continue
        src = cell.get('source', [])
        src_joined = ''.join(src)
        if 'def categorize_transactions' in src_joined:
            new_src = []
            for line in src:
                # Fix lines that have literal \n (escaped) instead of real newlines
                if line.endswith('\\n') and not line.endswith('\n'):
                    # This is a line that was incorrectly written with literal backslash-n
                    # It should be a real newline-terminated line
                    fixed = line[:-2] + '\n'  # replace trailing \n literal with real \n
                    new_src.append(fixed)
                    changed = True
                    print(f"  Fixed literal \\\\n in: {line[:70]!r}")
                else:
                    new_src.append(line)
            cell['source'] = new_src

    if changed:
        with open(nb_file, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=1, ensure_ascii=False)
        print(f"Saved: {nb_file}")
    else:
        print(f"No changes: {nb_file}")

print("Done.")
