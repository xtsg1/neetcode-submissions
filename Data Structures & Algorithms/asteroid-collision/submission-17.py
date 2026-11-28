# exasm nov 28

# QUESTION
# asteroids arranged in a row
# indices are relative position
# value is size
# sign is direction + right, - left
# same speed for all
# two moving same direction will never meet ok
# collision rules big one wins, ties both lose

# APPROACH
# i think this is a stack to keep track of what survival state
# the logic is done on the end before appending to the stack
# watch for
    # the sign is opposite of last element in stack
    # the relative size
# one thing that must be accounted for
# any remaining asteroids can still collide

# RT: O(n)
# MEM: O(n)

# WALK
# 2 4 -4 -1

# state:  -2 -2   

class Solution:

    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        state = []

        for a in asteroids:
            alive = True

            #         >>>               <<<
            while alive and state and (state[-1] > 0) and (a < 0): #definite crash

                if abs(state[-1]) < abs(a):
                    state.pop()

                elif abs(state[-1] == abs(a)):
                    state.pop()
                    alive = False
                
                elif abs(state[-1]) > abs(a):
                    alive = False
            
            if alive:
                state.append(a)
        
        return state
            




        