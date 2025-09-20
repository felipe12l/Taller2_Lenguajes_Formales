from automata.fa.dfa import DFA

# Definición del alfabeto permitido
letters = [chr(c) for c in range(ord('a'), ord('z')+1)]
digits = [str(d) for d in range(10)]
specials = ['@', '.', 'u', 'p', 't', 'c', 'e', 'd', 'o']
alphabet = set(letters + digits + specials)

# Todos los estados (incluyendo pozo)
states = {f'q{i}' for i in range(14)} | {'qd'}

# Construcción de las transiciones
transitions = {s: {} for s in states}

# q0: debe iniciar con letra
for ch in letters:
    transitions['q0'][ch] = 'q1'
for ch in alphabet - set(letters):
    transitions['q0'][ch] = 'qd'

# q1: puede leer letras/dígitos o '@'
for ch in letters + digits:
    transitions['q1'][ch] = 'q1'
transitions['q1']['@'] = 'q2'
for ch in alphabet - set(letters + digits + ['@']):
    transitions['q1'][ch] = 'qd'

# Secuencia fija @uptc.edu.co
fixed = [
    ('q2', 'u', 'q3'),
    ('q3', 'p', 'q4'),
    ('q4', 't', 'q5'),
    ('q5', 'c', 'q6'),
    ('q6', '.', 'q7'),
    ('q7', 'e', 'q8'),
    ('q8', 'd', 'q9'),
    ('q9', 'u', 'q10'),
    ('q10', '.', 'q11'),
    ('q11', 'c', 'q12'),
    ('q12', 'o', 'q13'),
]

for src, sym, dst in fixed:
    transitions[src][sym] = dst
    # todo símbolo distinto lleva a qd
    for ch in alphabet - {sym}:
        transitions[src][ch] = 'qd'

# q13 es final, pero cualquier símbolo adicional → qd
for ch in alphabet:
    transitions['q13'][ch] = 'qd'

# Estado pozo qd se cicla a sí mismo
for ch in alphabet:
    transitions['qd'][ch] = 'qd'

# Crear el DFA
dfa = DFA(
    states=states,
    input_symbols=alphabet,
    transitions=transitions,
    initial_state='q0',
    final_states={'q13'}
)

# --- Pruebas ---
tests = [
    "juan3@uptc.edu.co",
    "maria@uptc.edu.co",
    "abc123@uptc.edu.co",
    "123juan@uptc.edu.co",
    "juan@uptc.com",
    "MARIA@uptc.edu.co"
]

for t in tests:
    try:
        print(f"{t:25} -> {'Aceptado' if dfa.accepts_input(t) else 'Rechazado'}")
    except Exception:
        print(f"{t:25} -> Rechazado (símbolos inválidos)")
