import yaml

class TuringMachine:
    def __init__(self, config):
        self.states = config['states']
        self.input_alphabet = config['input_alphabet']
        self.tape_alphabet = config['tape_alphabet']
        self.initial_state = config['initial_state']
        self.accept_states = config['accept_states']
        self.transitions = config['transitions']

    def simulate(self, input_str, verbose=True):
        tape = list(input_str)
        head = 0
        state = self.initial_state
        steps = []

        # Asegura que haya al menos un blanco al final de la cinta
        tape.append('B')

        while True:
            # Guarda descripción instantánea
            id_description = f"({state}) {''.join(tape[:head])}[{tape[head]}]{''.join(tape[head+1:])}"
            steps.append(id_description)
            if verbose:
                print(id_description)

            # Verifica si está en estado de aceptación
            if state in self.accept_states:
                if verbose:
                    print(f"✅ Cadena aceptada en estado {state}\n")
                return True, steps

            current_symbol = tape[head] if head < len(tape) else 'B'
            rule = self.find_transition(state, current_symbol)

            if not rule:
                if verbose:
                    print(f"❌ No hay transición válida desde estado {state} con símbolo '{current_symbol}'. Cadena rechazada.\n")
                return False, steps

            # Aplica transición
            write_symbol = rule['write']
            tape[head] = write_symbol
            move = rule['move']
            state = rule['next']

            if move == 'R':
                head += 1
                if head == len(tape):
                    tape.append('B')
            elif move == 'L':
                head = max(0, head - 1)

    def find_transition(self, state, symbol):
        for t in self.transitions:
            if t['state'] == state and t['read'] == symbol:
                return t
        return None

def load_mt_from_yaml(filename):
    with open(filename, 'r') as file:
        data = yaml.safe_load(file)
    return TuringMachine(data['mt'])
