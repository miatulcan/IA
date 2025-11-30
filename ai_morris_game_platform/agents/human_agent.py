#codigo corregido
class HumanAgent:
    def __init__(self, agent_number, name="Human"):
        self.name = name
        self.agent_number = agent_number
        self.number_of_wins = 0

    def choose_move(self, state, move_choice_dict):
        # La UI (mouse) se encarga de llenar este diccionario
        move_choice_dict["move_choice"] = None

    def choose_capture(self, state, capture_choice_dict):
        # La UI se encarga también en fase de captura
        capture_choice_dict["capture_choice"] = None

#codigo daniel

""" class HumanAgent:
    def __init__(self, agent_number, name="Human"):
        self.name = name
        self.agent_number = agent_number
        self.number_of_wins = 0

    def choose_move(self, state):
        return None   # mouse decides

    def choose_capture(self, state):
        return None """