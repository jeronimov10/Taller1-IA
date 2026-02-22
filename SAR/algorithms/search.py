from algorithms.problems import SearchProblem
import algorithms.utils as utils
from world.game import Directions
from algorithms.heuristics import nullHeuristic


def tinyHouseSearch(problem: SearchProblem):
    """
    Returns a sequence of moves that solves tinyHouse. For any other building, the
    sequence of moves will be incorrect, so only use this for tinyHouse.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]


def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    # TODO: Add your code here
    utils.raiseNotDefined()


def breadthFirstSearch(problem: SearchProblem):
    """
    Search the shallowest nodes in the search tree first.
    """
    # TODO: Add your code here
    utils.raiseNotDefined()


def uniformCostSearch(problem: SearchProblem):
    """
    Search the node of least total cost first.
    """

    # TODO: Add your code here
    utils.raiseNotDefined()


def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """
    Search the node that has the lowest combined cost and heuristic first.
    """
    start = problem.getStartState()
    if problem.isGoalState(start):
        return []
    priority_queue = utils.PriorityQueue()
    priority_queue.push(start, heuristic(start, problem))
    g_score = {start: 0}
    came_from = {}
    while not priority_queue.isEmpty():
        current = priority_queue.pop()
        if problem.isGoalState(current):
            path = []
            while current != start:
                prev, action = came_from[current]
                path.append(action)
                current = prev
            path.reverse()
            return path
        for successor, action, step_cost in problem.getSuccessors(current):
            new_g = g_score[current] + step_cost
            if successor not in g_score or new_g < g_score[successor]:
                g_score[successor] = new_g
                f = new_g + heuristic(successor, problem)
                priority_queue.update(successor, f)
                came_from[successor] = (current, action)
    return []


# Abbreviations (you can use them for the -f option in main.py)
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
