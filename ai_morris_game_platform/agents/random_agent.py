# agents/random_agent.py
#codigo corregido
import random

class RandomAgent:
    def __init__(self, agent_num, name="RandomBot"):
        self.name = name
        self.number_of_wins = 0
        self.agent_number = agent_num

    def choose_move(self, state, move_choice_dict):
        moves = state.legal_moves(self.agent_number)
        if not moves:
            return None
        move_choice_dict["move_choice"] = random.choice(moves)

    def choose_capture(self, state, capture_choice_dict):
        captures = state.legal_captures(self.agent_number)
        if not captures:
            capture_choice_dict["capture_choice"] = None
        else:
            capture_choice_dict["capture_choice"] = random.choice(captures)


#codigo daniel
""" import random

class RandomAgent:
    def __init__(self, agent_num, name="RandomBot"):
        self.name = name
        self.number_of_wins = 0
        self.agent_number = agent_num


    def choose_move(self, state, move_choice_dict):
        if len(state.legal_moves(self.agent_number)) == 0:
            return None
        move_choice_dict["move_choice"] = random.choice(state.legal_moves(self.agent_number))


    def choose_capture(self, state, capture_choice_dict):
        choice = random.choice(state.legal_moves(self.agent_number))
        capture_choice_dict["capture_choice"] = choice[2]
 """