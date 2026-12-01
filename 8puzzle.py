import numpy as np
from queue import PriorityQueue

class State:
    def __init__(self,state,parent=None,g=0,h=0):
        self.state=state
        self.parent=parent
        self.g=g
        self.h=h
        self.f=g+h
    def __lt__(self,other):
        return self.f<other.f

class Puzzle:
    def __init__(self,initial_state,goal_state):
        self.initial_state=initial_state
        self.goal_state=goal_state
    def print_state(self,state):
        print(state)
        print()
    def is_goal(self,state):
        return np.array_equal(state,self.goal_state)
    def get_possible_moves(self,state):
        possible_moves=[]
        row,cols = np.where(state==0)
        r,c=int(row[0]),int(cols[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]

        for dr,dc in directions:
            nr,nc = r+dr,c+dc
            if 0<=nr<3 and 0<=nc<3:
                new_state=state.copy()
                new_state[r,c],new_state[nr,nc]=new_state[nr,nc],new_state[r,c]
                possible_moves.append(new_state)
        return possible_moves

    def heuristic(self,state):
        return int(np.count_nonzero((state!=self.goal_state) & (state!=0)))
    
    def solve(self):
        pq = PriorityQueue()
        start_h = self.heuristic(self.initial_state)
        start_node = State(self.initial_state,parent=None,g=0,h=start_h)
        pq.put((start_node.f,start_node))

        visited = {self.initial_state.tobytes():0}

        while not pq.empty():
            _,current=pq.get()
            if (self.is_goal(current.state)):
                return current
            for move in self.get_possible_moves(current.state):
                key = move.tobytes()
                new_g = current.g+1
                if key not in visited or new_g<visited[key]:
                    visited[key]=new_g
                    new_h=self.heuristic(move)
                    next_node = State(move,parent=current,g=new_g,h=new_h)
                    pq.put((next_node.f,next_node))

        return None
    
initial_state = np.array([[2, 8, 1], [0, 4, 3], [7, 6, 5]])
goal_state = np.array([[1, 2, 3], [8, 0, 4], [7, 6, 5]])

puzzle = Puzzle(initial_state,goal_state)
solution=puzzle.solve()

if solution is not None:
    path =[]
    curr=solution
    while curr is not None:
        path.append(curr.state)
        curr=curr.parent
    path.reverse()
    for step in path:
        puzzle.print_state(step)
    print("No of moves is: ",len(path)-1)
else:
    print("No solution found.")

    
