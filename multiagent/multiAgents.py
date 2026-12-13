# multiAgents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattanDistance
from game import Directions
import random, util

from game import Agent
from pacman import GameState

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def getAction(self, gameState: GameState):
        """
        You do not need to change this method, but you're welcome to.

        getAction chooses among the best options according to the evaluation function.

        Just like in the previous project, getAction takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legalMoves = gameState.getLegalActions()

        # Choose one of the best actions
        scores = [self.evaluationFunction(gameState, action) for action in legalMoves]
        bestScore = max(scores)
        bestIndices = [index for index in range(len(scores)) if scores[index] == bestScore]
        chosenIndex = random.choice(bestIndices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legalMoves[chosenIndex]

    def evaluationFunction(self, currentGameState: GameState, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (newFood) and Pacman position after moving (newPos).
        newScaredTimes holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successorGameState = currentGameState.generatePacmanSuccessor(action)
        newPos = successorGameState.getPacmanPosition()
        newFood = successorGameState.getFood()
        newGhostStates = successorGameState.getGhostStates()
        newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

        "*** YOUR CODE HERE ***"
        if successorGameState.isWin():
            return float('inf')
        if successorGameState.isLose():
            return -float('inf')

        score = successorGameState.getScore()
        food = newFood.asList()
        if food:
            score += 10.0 / (min(manhattanDistance(newPos, dot) for dot in food) + 1)
        score -= 4.0 * len(food)

        capsules = successorGameState.getCapsules()
        if capsules:
            score += 8.0 / (min(manhattanDistance(newPos, capsule) for capsule in capsules) + 1)
            score -= 12.0 * len(capsules)

        for ghost, scared_time in zip(newGhostStates, newScaredTimes):
            distance = manhattanDistance(newPos, ghost.getPosition())
            if scared_time > 0:
                score += 20.0 / (distance + 1)
            elif distance == 0:
                return -float('inf')
            else:
                score -= 3.0 / distance

        if action == Directions.STOP:
            score -= 5.0
        return score

def scoreEvaluationFunction(currentGameState: GameState):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return currentGameState.getScore()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, evalFn = 'scoreEvaluationFunction', depth = '2'):
        self.index = 0 # Pacman is always agent index 0
        self.evaluationFunction = util.lookup(evalFn, globals())
        self.depth = int(depth)

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action from the current gameState using self.depth
        and self.evaluationFunction.

        Here are some method calls that might be useful when implementing minimax.

        gameState.getLegalActions(agentIndex):
        Returns a list of legal actions for an agent
        agentIndex=0 means Pacman, ghosts are >= 1

        gameState.generateSuccessor(agentIndex, action):
        Returns the successor game state after an agent takes an action

        gameState.getNumAgents():
        Returns the total number of agents in the game

        gameState.isWin():
        Returns whether or not the game state is a winning state

        gameState.isLose():
        Returns whether or not the game state is a losing state
        """
        num_agents = gameState.getNumAgents()

        def value(state, agent_index, depth):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            actions = state.getLegalActions(agent_index)
            if not actions:
                return self.evaluationFunction(state)
            next_agent = (agent_index + 1) % num_agents
            next_depth = depth + 1 if next_agent == 0 else depth
            scores = [value(state.generateSuccessor(agent_index, action),
                            next_agent, next_depth) for action in actions]
            return max(scores) if agent_index == 0 else min(scores)

        actions = gameState.getLegalActions(0)
        if not actions:
            return None
        best_action = actions[0]
        best_score = -float('inf')
        for action in actions:
            score = value(gameState.generateSuccessor(0, action),
                          1 % num_agents, 0 if num_agents > 1 else 1)
            if score > best_score:
                best_score, best_action = score, action
        return best_action

class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the minimax action using self.depth and self.evaluationFunction
        """
        num_agents = gameState.getNumAgents()

        def value(state, agent_index, depth, alpha, beta):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            actions = state.getLegalActions(agent_index)
            if not actions:
                return self.evaluationFunction(state)
            next_agent = (agent_index + 1) % num_agents
            next_depth = depth + 1 if next_agent == 0 else depth
            if agent_index == 0:
                result = -float('inf')
                for action in actions:
                    child = state.generateSuccessor(agent_index, action)
                    result = max(result, value(child, next_agent, next_depth, alpha, beta))
                    if result > beta:
                        return result
                    alpha = max(alpha, result)
                return result
            result = float('inf')
            for action in actions:
                child = state.generateSuccessor(agent_index, action)
                result = min(result, value(child, next_agent, next_depth, alpha, beta))
                if result < alpha:
                    return result
                beta = min(beta, result)
            return result

        actions = gameState.getLegalActions(0)
        if not actions:
            return None
        alpha, beta = -float('inf'), float('inf')
        best_action, best_score = actions[0], -float('inf')
        for action in actions:
            child = gameState.generateSuccessor(0, action)
            score = value(child, 1 % num_agents, 0 if num_agents > 1 else 1, alpha, beta)
            if score > best_score:
                best_score, best_action = score, action
            alpha = max(alpha, best_score)
        return best_action

class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def getAction(self, gameState: GameState):
        """
        Returns the expectimax action using self.depth and self.evaluationFunction

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        num_agents = gameState.getNumAgents()

        def value(state, agent_index, depth):
            if depth == self.depth or state.isWin() or state.isLose():
                return self.evaluationFunction(state)
            actions = state.getLegalActions(agent_index)
            if not actions:
                return self.evaluationFunction(state)
            next_agent = (agent_index + 1) % num_agents
            next_depth = depth + 1 if next_agent == 0 else depth
            values = [value(state.generateSuccessor(agent_index, action),
                            next_agent, next_depth) for action in actions]
            if agent_index == 0:
                return max(values)
            return sum(values) / len(values)

        actions = gameState.getLegalActions(0)
        if not actions:
            return None
        best_action, best_score = actions[0], -float('inf')
        next_agent = 1 % num_agents
        for action in actions:
            score = value(gameState.generateSuccessor(0, action), next_agent,
                          0 if num_agents > 1 else 1)
            if score > best_score:
                best_action, best_score = action, score
        return best_action

def betterEvaluationFunction(currentGameState: GameState):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    if currentGameState.isWin():
        return float('inf')
    if currentGameState.isLose():
        return -float('inf')

    position = currentGameState.getPacmanPosition()
    food = currentGameState.getFood().asList()
    capsules = currentGameState.getCapsules()
    ghosts = currentGameState.getGhostStates()

    score = currentGameState.getScore()
    if food:
        distances = [manhattanDistance(position, dot) for dot in food]
        score += 12.0 / (min(distances) + 1)
        score -= 4.0 * len(food)
    score -= 18.0 * len(capsules)
    if capsules:
        score += 6.0 / (min(manhattanDistance(position, item) for item in capsules) + 1)

    for ghost in ghosts:
        distance = manhattanDistance(position, ghost.getPosition())
        if ghost.scaredTimer > 0:
            score += 25.0 / (distance + 1)
        elif distance == 0:
            return -float('inf')
        else:
            score -= 5.0 / distance
    return score

# Abbreviation
better = betterEvaluationFunction
