from search import SearchSpace

class PacmanFoodSearchSpace(SearchSpace):
    def __init__(self, state):
        self.board = state

    def get_start_state(self):
        return self.board

    def is_final_state(self, state):
        return len(self.board["food"]) == 0

    def get_successors(self, state):
        successors = []
        directions = [(-1, 0, "NORTH"), (1, 0, "SOUTH"), (0, -1, "WEST"), (0, 1, "EAST")]
        for dir in directions:
            if (self.board["pacman"][0] + dir[0], self.board["pacman"][1] + dir[1]) not in self.board["walls"]:
                self.board["pacman"][0] += dir[0]
                self.board["pacman"][1] += dir[1]
                if (self.board["pacman"] in self.board["food"]):
                    self.board["food"].remove(self.board["pacman"])

                successors.append(self.board)