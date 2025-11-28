import torch


def eight_puzzle_heuristic(state, search_space):
    return torch.sum(state != search_space.goal).item()


def food_heuristic(state, search_space):
    sum = 0
    for food_pos in state[1]:
        sum += abs(state[0][0] - food_pos[0]) + abs(state[0][1] - food_pos[1])
    
    return sum