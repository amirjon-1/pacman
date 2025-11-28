from search import SearchSpace

class PacmanFoodSearchSpace(SearchSpace):
    def __init__(self, state):
        self.board = state

    def get_start_state(self):
        pacman = self.board["pacman"]
        food = frozenset(self.board["food"])
        return (pacman, food)


    def is_final_state(self, state):
        return len(state[1]) == 0

    def get_successors(self, state):
        successors = []
        directions = [(0, 1, "North"), (0, -1, "South"), (1, 0, "East"), (-1, 0, "West")]
        for dir in directions:
            new_pos = (state[0][0] + dir[0], state[0][1] + dir[1])
            if (new_pos not in self.board["walls"]):

                if new_pos in state[1]:
                    new_food = frozenset(state[1] - {new_pos})
                else:
                    new_food = state[1]

                new_state = (new_pos, new_food)

                successors.append((new_state, dir[2], 1))
        
        return successors