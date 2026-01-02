import random
import math


BOT_NAME = "The Half Blood Prince" # INSERT NAME FOR YOUR BOT HERE OR IT WILL THROW AN EXCEPTION


class RandomAgent:
    """Agent that picks a random available move.  You should be able to beat it."""
  
    rseed = None  # change this to a value if you want consistent random choices

    def __init__(self):
        if self.rseed is None:
            self.rstate = None
        else:
            random.seed(self.rseed)
            self.rstate = random.getstate()

    def get_move(self, state):
        if self.rstate is not None:
            random.setstate(self.rstate)
        return random.choice(state.successors())


class HumanAgent:
    """Prompts user to supply a valid move.  Very slow and not always smart."""

    def get_move(self, state, depth=None):
        move__state = dict(state.successors())
        prompt = "Kindly enter your move {}: ".format(sorted(move__state.keys()))
        move = None
        while move not in move__state:
            try:
                move = int(input(prompt))
            except ValueError:
                continue
        return move, move__state[move]


class MinimaxAgent:
    """Artificially intelligent agent that uses minimax to optimally select the best move."""

    def get_move(self, state):
        """Select the best available move, based on minimax value."""
        nextp = state.next_player()
        best_util = -math.inf if nextp == 1 else math.inf
        best_move = None
        best_state = None

        for move, state in state.successors():
            util = self.minimax(state)
            if ((nextp == 1) and (util > best_util)) or ((nextp == -1) and (util < best_util)):
                best_util, best_move, best_state = util, move, state
        return best_move, best_state

    def minimax(self, state):
        """Determine the minimax utility value of the given state.
        Gets called by get_move() to determine the value of each successor state.
        Args:
            state: a connect383.GameState object representing the current board
        Returns: the exact minimax utility value of the state
        """
        #checking if we are at a terminal state
        if (state.is_full()):
            #at terminal, return utility 
            return state.utility()
        #for player1 => MAX 
        if state.next_player() == 1:
            #best value at start is -INF
            value = -math.inf
            #go through all the succ States, and get the max between our them and curr Value
            for move, stateSucc in state.successors():
                compareVal = self.minimax(stateSucc)
                value = max(value, compareVal)
        #otherwise, we are taking the MIN
        if state.next_player() == -1:
            value = math.inf
            for move, stateSucc in state.successors():
                compareVal = self.minimax(stateSucc)
                value = min(value, compareVal)
        
        return value

class MinimaxLookaheadAgent(MinimaxAgent):
    """Artificially intelligent agent that uses depth-limited minimax to select the best move.
 
    Hint: Consider what you did for MinimaxAgent. What do you need to change to get what you want? 
    """

    def __init__(self, depth_limit):
        self.depth_limit = depth_limit

    def minimax(self, state):
        """Determine the heuristically estimated minimax utility value of the given state.

        Gets called by get_move() to determine the value of successor states.

        The depth data member (set in the constructor) determines the maximum depth of the game 
        tree that gets explored before estimating the state utilities using the evaluation() 
        function.  If depth is 0, no traversal is performed, and minimax returns the results of 
        a call to evaluation().  If depth is None, the entire game tree is traversed.

        Args:
            state: a connect383. GameState object representing the current board

        Returns: the (possibly estimated) minimax utility value of the state
        """
        
        return self.minimax_depth(state, self.depth_limit, 0)

    def minimax_depth(self, state, max_depth, curr_depth):
        """This is just a helper method for minimax(). Feel free to use it or not. """
        
        #if we are at the last node, but we still have more depth to go  ->
        #depth is larger than the number of total moves for a game
        #*********
        #if curr_depth >= max_depth:
        if (state.is_full()):
            return state.utility()
            
        #once we are at the correct depth, perform evaluation on that node
        if curr_depth == max_depth:
            return self.evaluation(state)

        if state.next_player() == 1:
            value = -math.inf 
            for move, stateSucc in state.successors(): 
                value = max(value, self.minimax_depth(stateSucc, max_depth, curr_depth + 1))
        
        if state.next_player() == -1:
            value = math.inf
            for move, stateSucc in state.successors():
                value = min(value, self.minimax_depth(stateSucc, max_depth, curr_depth + 1))
        
        return value

    def evaluation(self, state):
        """Estimate the utility value of the game state based on features.

        Gets called by minimax() once the depth limit has been reached.  
        N.B.: This method must run in "constant" time for all states!

        Args:
            state: a connect383.GameState object representing the current board

        Returns: a heuristic estimate of the utility value of the state
        """
        
        def streaks(lst):  
            """Get the lengths of all the streaks of the same element in a sequence."""
            rets = []  # list of (element, length) tuples
            prev = lst[0]
            curr_len = 1
            for curr in lst[1:]:
                if curr == prev:
                    curr_len += 1
                else:
                    rets.append((prev, curr_len))
                    prev = curr
                    curr_len = 1
            rets.append((prev, curr_len))
            #print("rets: ", rets)
            return rets

        p1, p2 = 0, 0
        runs = state.get_rows() + state.get_diags() + state.get_cols()
        for run in runs:
             s = streaks(run)
             for index in range(len(s)):
                elt = s[index][0]
                length = s[index][0]
                if (elt == 1) and (length >= 3):
                    p1 += length**2
                    if index > 0 and index < len(s) - 1:
                        if s[index-1][0] == 0 and s[index+1][0] == 0:
                            p1 -= length**2
                            p1 += (length+1)**2
                elif (elt == -1) and (length >= 3):
                    p2 += length**2
                    if index > 0 and index < len(s) - 1:
                        if s[index-1][0] == 0 and s[index+1][0] == 0:
                            p2 -= length**2
                            p2 += (length+1)**2
        return p1 - p2

class AltMinimaxLookaheadAgent(MinimaxAgent):
    """Alternative heursitic agent used for testing."""

    def __init__(self, depth_limit):
        self.depth_limit = depth_limit

    def minimax(self, state):
        """Determine the heuristically estimated minimax utility value of the given state."""
        #
        # Fill this in, if it pleases you.
        #
        return 19  # Change this line, unless you have something better to do.


class MinimaxPruneAgent(MinimaxAgent):
    """Computer agent that uses minimax with alpha-beta pruning to select the best move.
    
    Hint: Consider what you did for MinimaxAgent.  What do you need to change to prune a
    branch of the state space? 
    """
    def minimax(self, state):
        """Determine the minimax utility value the given state using alpha-beta pruning.

        The value should be equal to the one determined by MinimaxAgent.minimax(), but the 
        algorithm should do less work.  You can check this by inspecting the value of the class 
        variable GameState.state_count, which keeps track of how many GameState objects have been 
        created over time.  This agent does not have a depth limit.

        N.B.: When exploring the game tree and expanding nodes, you must consider the child nodes
        in the order that they are returned by GameState.successors().  That is, you cannot prune
        the state reached by moving to column 4 before you've explored the state reached by a move
        to column 1 (we're trading optimality for gradeability here).

        Args: 
            state: a connect383.GameState object representing the current board

        Returns: the minimax utility value of the state
        """

        if state.is_full():
            return state.utility()
        else:
            return self.alphabeta(state, -math.inf, math.inf)

    def alphabeta(self, state,alpha, beta):
        """This is just a helper method for minimax(). Feel free to use it or not."""

        if state.is_full(): 
            return state.utility()

        if state.next_player() == 1: 
            value = -math.inf
            for move, stateSucc in state.successors(): 
                value = max(value, self.alphabeta(stateSucc, alpha, beta))
                if value > alpha:
                    alpha = value
                if value >= beta:
                    break
        
        if state.next_player() == -1:
            value = math.inf
            for move, stateSucc in state.successors(): 
                value = min(value, self.alphabeta(stateSucc, alpha, beta))
                if value < beta:
                    beta = value
                if value <= alpha:
                    break
        return value


def get_agent(tag):
    if tag == 'random':
        return RandomAgent()
    elif tag == 'human':
        return HumanAgent()
    elif tag == 'mini':
        return MinimaxAgent()
    elif tag == 'prune':
        return MinimaxPruneAgent()
    elif tag.startswith('look'):
        depth = int(tag[4:])
        return MinimaxLookaheadAgent(depth)
    elif tag.startswith('alt'):
        depth = int(tag[3:])
        return AltMinimaxLookaheadAgent(depth)
    else:
        raise ValueError("bad agent tag: '{}'".format(tag))       
