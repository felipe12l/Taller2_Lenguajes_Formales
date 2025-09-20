from automata.fa.nfa import NFA


uppercase = [chr(c) for c in range(ord('A'), ord('Z')+1)]
lowercase = [chr(c) for c in range(ord('a'), ord('z')+1)]
digits = [str(d) for d in range(10)]
alphabet = set(uppercase + lowercase + digits)


nfa = NFA(
    states={'q0', 'q1', 'q2'},
    input_symbols=alphabet,
    transitions={
        
        'q0': {ch: {'q1'} for ch in uppercase},

        
        'q1': {**{ch: {'q1'} for ch in lowercase},
               **{ch: {'q2'} for ch in digits}},

        
        'q2': {ch: {'q2'} for ch in digits},
    },
    initial_state='q0',
    final_states={'q2'}
)

# --- Pruebas ---
aceptadas = ["A123", "Sogamoso2025", "Uptc9", "X0", "Z99"]
rechazadas = ["1234", "soga2025", "UPTC", "aX99", "AA1"]

print("=== Pruebas con NFA ===")
for w in aceptadas:
    print(f"{w:15} -> {'Aceptada' if nfa.accepts_input(w) else 'Rechazada'}")

for w in rechazadas:
    print(f"{w:15} -> {'Aceptada' if nfa.accepts_input(w) else 'Rechazada'}")
