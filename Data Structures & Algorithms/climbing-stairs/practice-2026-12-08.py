# YELLOW 2026-12-08 | brute-force recursion on purpose (decision tree, backtracking), correct but Time Limit Exceeded | O(2^n) time, O(n) depth + every path stored | next: return counts, add a memo, then the loop | redo ~Dec 12
# practice rep, not synced by NeetCode (TLE submissions don't sync)

# trying the recurisve solution this time nonoptimal on purpose for learning sake

# APPROACH
# base case #1: is the accumulated steps is larger than n
# base case #2: is its equal to n
# how to keep track of distinct ways?
# use extra memory? store paths as a tuple, add to set whenever base case surfaces?
# non efficient but thats the point im learning here
# promise at each call: step 1 or 2, track current path


class Solution:


    def climbStairs(self, n: int) -> int:

        def traverse(path: list[int], step: int, paths: set[tuple(int)]) -> None:

            if step > n:
                return
            elif step == n:
                way = tuple(path.copy())
                paths.add(way)
                return

            # 1 step branch 
            step += 1
            path.append(1)
            traverse(path=path, step=step, paths=paths)
            step -= 1
            path.pop() #pop last element

            # 2 step branch
            step += 2
            path.append(2)
            traverse(path=path, step=step, paths=paths)
            step -= 2
            path.pop()

            return
        
        paths = set()
        traverse(path=[], step=0, paths=paths)
        distinct = len(paths)
        return distinct
