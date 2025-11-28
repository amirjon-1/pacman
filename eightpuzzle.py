from heuristics import eight_puzzle_heuristic
from search import SearchSpace, breadth_first_search, depth_first_search, a_star_search
import sys
from torch import tensor
import torch


class EightPuzzleSearchSpace(SearchSpace):

    def __init__(self, initial_board):
        self.board = initial_board
        self.goal = tensor([[1,2,3],[4,5,6],[7,8,0]])

    def get_start_state(self):
        return self.board.clone()

    def is_final_state(self, state):
        return torch.equal(state, self.goal)

    def get_successors(self, state):
        board = state
        
        successors = []
        zero_pos = (board == 0).nonzero()
        zero_row = zero_pos[0, 0].item()
        zero_col = zero_pos[0, 1].item()
        
        directions = [(-1, 0, "North"), (1, 0, "South"), (0, -1, "West"), (0, 1, "East")]

        for rowChange, colChange, direction in directions:
            movRow = zero_row + rowChange
            movCol = zero_col + colChange
            if 0 <= movRow < 3 and 0 <= movCol < 3:
                new_board = board.clone()
                new_board[zero_row, zero_col], new_board[movRow, movCol] = new_board[movRow, movCol].clone(), new_board[zero_row, zero_col].clone()
                successors.append((new_board, direction, 1))

        return successors

example_eight_puzzles = [
    tensor([[1, 2, 3], [4, 5, 6], [7, 8, 0]]),
    tensor([[1, 2, 3], [4, 5, 0], [7, 8, 6]]),
    tensor([[1, 2, 3], [4, 0, 5], [7, 8, 6]]),
    tensor([[1, 0, 3], [4, 2, 5], [7, 8, 6]]),
    tensor([[0, 1, 3], [4, 2, 5], [7, 8, 6]]),
    tensor([[4, 1, 3], [0, 2, 5], [7, 8, 6]]),
    tensor([[4, 1, 3], [2, 0, 5], [7, 8, 6]]),
    tensor([[4, 1, 3], [2, 8, 5], [7, 0, 6]]),
    tensor([[4, 1, 3], [2, 8, 5], [7, 6, 0]]),
    tensor([[4, 1, 3], [2, 8, 0], [7, 6, 5]]),
    tensor([[4, 1, 0], [2, 8, 3], [7, 6, 5]]),
    tensor([[4, 0, 1], [2, 8, 3], [7, 6, 5]]),
    tensor([[0, 4, 1], [2, 8, 3], [7, 6, 5]]),
    tensor([[2, 4, 1], [0, 8, 3], [7, 6, 5]]),
]


if __name__ == "__main__":
    try:
        solution_depth = int(sys.argv[1])
        assert 0 <= solution_depth < len(example_eight_puzzles)
    except Exception:
        print(
            f"Usage: python eightpuzzle.py SOLUTION_DEPTH\n  where 0 <= SOLUTION_DEPTH <= {len(example_eight_puzzles)-1}"
        )
        exit()

    space = EightPuzzleSearchSpace(example_eight_puzzles[solution_depth])
    print("\nRunning breadth first search:")
    result = breadth_first_search(space)
    print(result)

    if len(sys.argv) > 2 and sys.argv[2] == "astar":
        print("\nRunning A* search with your current heuristic:")
        result = a_star_search(space, eight_puzzle_heuristic)
        print(result)

    # space = EightPuzzleSearchSpace(tensor([[4, 1, 3], [0, 2, 5], [7, 8, 6]]))
    
    # print(space.get_successors(space.get_start_state()))



