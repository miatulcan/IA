# agents/mcts_agent.py
import math
import random

class MCTSAgent:
    def __init__(self, agent_num, name="MCTSBot", iterations=200):
        self.name = name
        self.number_of_wins = 0
        self.agent_number = agent_num
        self.iterations = iterations

    # ============================
    #    HEURÍSTICA — COLOCACIÓN
    # ============================
    def smart_placing_move(self, state, moves):
        """
        Heurística para mejorar la fase de colocación:
        1) Formar molino si es posible
        2) Bloquear molino del rival si está a punto
        """
        opponent = 2 if self.agent_number == 1 else 1

        # 1️⃣ Intentar formar molino con este movimiento
        for move in moves:  # ("place", None, pos)
            pos = move[2]
            temp = state.copy()
            mill, _, _ = temp.apply_move(move)
            if mill:
                return move  # ¡Formamos molino!

        # 2️⃣ Intentar bloquear un molino del enemigo
        for move in moves:
            pos = move[2]
            temp = state.copy()
            temp.board[pos] = opponent  # simulamos al enemigo
            if temp.formed_mill(pos, opponent):
                return move  # bloquear

        return None  # no hay jugada inteligente

    # ============================
    #     PRINCIPAL MCTS
    # ============================
    def mcts_search(self, root_state):
        root = MCTSNode(
            state=root_state.copy(),
            parent=None,
            move=None,
            player_to_move=root_state.cur
        )

        for _ in range(self.iterations):
            node = root

            # 1. SELECCIÓN
            while not node.is_terminal() and node.is_fully_expanded():
                node = node.best_child()

            # 2. EXPANSIÓN
            if not node.is_terminal() and not node.is_fully_expanded():
                node = node.expand()

            # 3. SIMULACIÓN
            result = self.rollout(node.state.copy(), node.player)

            # 4. BACKPROPAGACIÓN
            self.backpropagate(node, result)

        if not root.children:
            legal = root_state.legal_moves(self.agent_number)
            if not legal:
                return None
            return random.choice(legal)

        best = max(root.children, key=lambda c: c.visits)
        return best.move

    # ============================
    #      ROLLOUT ALEATORIO
    # ============================
    def rollout(self, state, player):
        cur = player
        while not state.is_terminal():
            moves = state.legal_moves(cur)
            if not moves:
                break

            move = random.choice(moves)
            mill, src, dst = state.apply_move(move)

            if mill:
                captures = state.legal_captures()
                if captures:
                    state.apply_capture(random.choice(captures))

            cur = 1 if cur == 2 else 2

        winner = state.winner()
        if winner == self.agent_number:
            return 1
        elif winner is None:
            return 0
        else:
            return -1

    # ============================
    #   RETROPROPAGACIÓN DEL MCTS
    # ============================
    def backpropagate(self, node, result):
        while node is not None:
            node.visits += 1
            node.wins += result
            node = node.parent

    # ============================
    #   API DEL MOTOR DEL JUEGO
    # ============================
    def choose_move(self, state, move_choice_dict):
        moves = state.legal_moves(self.agent_number)
        if not moves:
            return None

        # 💡 PRIORIZAR HEURÍSTICA EN COLOCACIÓN
        if state.phase == "placing":
            heur_move = self.smart_placing_move(state, moves)
            if heur_move is not None:
                move_choice_dict["move_choice"] = heur_move
                return
        
        # Si no hay jugada inteligente → MCTS
        best_move = self.mcts_search(state)
        move_choice_dict["move_choice"] = best_move

    def choose_capture(self, state, capture_choice_dict):
        captures = state.legal_captures()
        if captures:
            capture_choice_dict["capture_choice"] = random.choice(captures)
        else:
            capture_choice_dict["capture_choice"] = None


# ================================================================
#                        MCTS NODE
# ================================================================
class MCTSNode:
    def __init__(self, state, parent=None, move=None, player_to_move=None):
        self.state = state
        self.parent = parent
        self.move = move
        self.player = player_to_move
        self.children = []
        self.wins = 0.0
        self.visits = 0

        moves = state.legal_moves(self.player)
        self.untried_moves = list(moves) if moves else []

    def is_terminal(self):
        return self.state.is_terminal()

    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def expand(self):
        if not self.untried_moves:
            return None

        move = self.untried_moves.pop()

        next_state = self.state.copy()
        mill, _, _ = next_state.apply_move(move)

        if mill:
            caps = next_state.legal_captures()
            if caps:
                next_state.apply_capture(random.choice(caps))

        next_player = 1 if self.player == 2 else 2

        child = MCTSNode(
            state=next_state,
            parent=self,
            move=move,
            player_to_move=next_player
        )

        self.children.append(child)
        return child

    def best_child(self, c_param=1.414):
        best = None
        best_score = -float("inf")

        for child in self.children:
            exp = child.wins / child.visits if child.visits > 0 else 0
            exploration = c_param * math.sqrt(math.log(max(1, self.visits)) / (1 + child.visits))
            score = exp + exploration

            if score > best_score:
                best_score = score
                best = child

        return best
