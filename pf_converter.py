import json
from pathlib import Path
from itertools import combinations

def load_grammar(filepath: str) -> dict:
    """Lee el JSON y convierte las reglas a sets de tuplas para facilitar los bucles."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "sigma": set(data["sigma"]),
        "V": list(data["V"]),  # Lista para mantener el orden al imprimir/guardar
        "start": data["inicial"],
        "rules": {
            var: {tuple(rhs) for rhs in rhss}
            for var, rhss in data["reglas"].items()
        },
    }


def save_grammar(grammar: dict, filepath: str) -> None:
    """Convierte la estructura interna de vuelta al formato JSON exigido y lo guarda."""
    output = {
        "sigma": sorted(grammar["sigma"]),
        "V": grammar["V"],
        "inicial": grammar["start"],
        "reglas": {
            var: [list(rhs) for rhs in grammar["rules"].get(var, set())]
            for var in grammar["V"]
            if grammar["rules"].get(var)
        },
    }

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)


def print_grammar(grammar: dict, stage_title: str) -> None:
    """Imprime la gramática en consola de forma legible después de cada etapa."""
    print(f"\n=== {stage_title} ===")
    print(f"Start: {grammar['start']} | V: {grammar['V']} | Sigma: {sorted(grammar['sigma'])}")
    for var in grammar["V"]:
        rhss = grammar["rules"].get(var, set())
        if not rhss:
            continue
        formatted = [" ".join(rhs) if rhs else "ε" for rhs in rhss]
        print(f"  {var} -> {' | '.join(formatted)}")


# --- ETAPAS DEL TEOREMA 2.9 (Tu lógica va aquí) ---

def step_1_new_start(grammar: dict) -> None:
    used_symbols = set(grammar["V"]) | grammar["sigma"]
    index = 0
    new_start = f"S{index}"
    while new_start in used_symbols:
        index += 1
        new_start = f"S{index}"

    old_start = grammar["start"]
    grammar["V"].insert(0, new_start)
    grammar["rules"][new_start] = {(old_start,)}
    grammar["start"] = new_start


def step_2_remove_epsilon(grammar: dict) -> None:
    start = grammar["start"]
    variables = grammar["V"]
    rules = grammar["rules"]

    removed_epsilon: set[str] = set()

    while True:
        target_var = None
        for var in variables:
            if var != start and () in rules.get(var, set()):
                target_var = var
                break

        if target_var is None:
            break

        rules[target_var].remove(())
        removed_epsilon.add(target_var)

        for lhs in variables:
            current_productions = list(rules.get(lhs, set()))
            for rhs in current_productions:
                positions = [i for i, sym in enumerate(rhs) if sym == target_var]
                if not positions:
                    continue

                for r in range(1, len(positions) + 1):
                    for drop_indices in combinations(positions, r):
                        drop_set = set(drop_indices)
                        new_rhs = tuple(
                            sym for i, sym in enumerate(rhs) if i not in drop_set
                        )
                        if len(new_rhs) == 0 and lhs in removed_epsilon:
                            continue
                        rules.setdefault(lhs, set()).add(new_rhs)


def step_3_remove_unit_rules(grammar: dict) -> None:
    variables = grammar["V"]
    var_set = set(variables)
    rules = grammar["rules"]

    removed_units: set[tuple[str, str]] = set()

    while True:
        unit_pair = None
        for lhs in variables:
            for rhs in rules.get(lhs, set()):
                if len(rhs) == 1 and rhs[0] in var_set:
                    unit_pair = (lhs, rhs[0])
                    break
            if unit_pair is not None:
                break

        if unit_pair is None:
            break

        lhs, target_var = unit_pair
        rules[lhs].remove((target_var,))
        removed_units.add((lhs, target_var))

        for rhs in list(rules.get(target_var, set())):
            if len(rhs) == 1 and rhs[0] in var_set:
                if (lhs, rhs[0]) in removed_units:
                    continue
            rules.setdefault(lhs, set()).add(rhs)


def step_4_convert_to_cnf(grammar: dict) -> None:
    sigma_set = grammar["sigma"]
    original_vars = list(grammar["V"])
    variables = grammar["V"]
    rules = grammar["rules"]

    used_symbols = set(variables) | sigma_set
    terminal_vars: dict[str, str] = {}
    new_rules: dict[str, set[tuple[str, ...]]] = {v: set() for v in variables}

    terminal_counter = 0
    aux_counter = 1

    def get_terminal_var(terminal: str) -> str:
        nonlocal terminal_counter
        if terminal not in terminal_vars:
            while f"U{terminal_counter}" in used_symbols:
                terminal_counter += 1
            t_var = f"U{terminal_counter}"
            terminal_counter += 1
            used_symbols.add(t_var)
            terminal_vars[terminal] = t_var
            variables.append(t_var)
            new_rules[t_var] = {(terminal,)}
        return terminal_vars[terminal]

    def get_aux_var() -> str:
        nonlocal aux_counter
        while f"A{aux_counter}" in used_symbols:
            aux_counter += 1
        a_var = f"A{aux_counter}"
        aux_counter += 1
        used_symbols.add(a_var)
        variables.append(a_var)
        new_rules[a_var] = set()
        return a_var

    for lhs in original_vars:
        for rhs in rules.get(lhs, set()):
            if len(rhs) <= 1:
                new_rules[lhs].add(rhs)
                continue

            # Reemplazar terminales por variables cuando len(rhs) >= 2
            converted_rhs = [
                get_terminal_var(sym) if sym in sigma_set else sym
                for sym in rhs
            ]

            if len(converted_rhs) == 2:
                new_rules[lhs].add(tuple(converted_rhs))
            else:
                # Dividir A -> u1 u2 ... uk en reglas binarias
                current_lhs = lhs
                for i in range(len(converted_rhs) - 2):
                    next_var = get_aux_var()
                    new_rules[current_lhs].add((converted_rhs[i], next_var))
                    current_lhs = next_var
                new_rules[current_lhs].add(tuple(converted_rhs[-2:]))

    grammar["rules"] = new_rules


def verify_cnf(grammar: dict) -> bool:
    """Verifica la Definición 2.8."""
    sigma_set = grammar["sigma"]
    var_set = set(grammar["V"])
    start = grammar["start"]
    errors: list[str] = []

    for lhs, productions in grammar["rules"].items():
        if lhs not in var_set:
            errors.append(f"Variable '{lhs}' no está declarada en V.")
            continue

        for rhs in productions:
            if len(rhs) == 0:
                if lhs != start:
                    errors.append(f"Regla ε inválida fuera de la variable inicial: {lhs} -> ε")
            elif len(rhs) == 1:
                if rhs[0] not in sigma_set:
                    errors.append(f"Regla de longitud 1 no lleva a un terminal: {lhs} -> {rhs[0]}")
            elif len(rhs) == 2:
                b_sym, c_sym = rhs
                if b_sym not in var_set or c_sym not in var_set:
                    errors.append(f"Regla de longitud 2 contiene terminales o símbolos inválidos: {lhs} -> {rhs}")
                if b_sym == start or c_sym == start:
                    errors.append(f"La variable inicial aparece en el lado derecho: {lhs} -> {rhs}")
            else:
                errors.append(f"Regla con longitud mayor a 2: {lhs} -> {rhs}")

    if errors:
        print("\nErrores de FNC encontrados:")
        for err in errors:
            print(f"  - {err}")

    return len(errors) == 0


# --- FLUJO PRINCIPAL ---

def main() -> None:
    base_dir = Path(__file__).parent
    input_path = base_dir / "gramatica.json"
    output_path = base_dir / "fnc.json"

    grammar = load_grammar(str(input_path))
    print_grammar(grammar, "Gramática inicial")

    step_1_new_start(grammar)
    print_grammar(grammar, "Etapa 1: Nueva variable inicial")

    step_2_remove_epsilon(grammar)
    print_grammar(grammar, "Etapa 2: Eliminación de reglas ε")

    step_3_remove_unit_rules(grammar)
    print_grammar(grammar, "Etapa 3: Eliminación de reglas unitarias")

    step_4_convert_to_cnf(grammar)
    print_grammar(grammar, "Etapa 4: Forma Normal de Chomsky")

    is_valid = verify_cnf(grammar)
    print(f"\n¿Cumple Definición 2.8?: {is_valid}")

    save_grammar(grammar, str(output_path))
    print(f"Resultado guardado en: {output_path}")


if __name__ == "__main__":
    main()