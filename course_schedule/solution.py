class Solution:

        def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
            # Build graph: prereq -> course
            graph = [[] for _ in range(numCourses)]
            for course, pre in prerequisites:
                graph[pre].append(course)

            # 0 = unvisited, 1 = visiting (in current chain), 2 = checked (safe)
            state = [0] * numCourses

            def dfs(course):
                
                if state[course] == 1:
                    return False
                
                if state[course] == 2:
                    return True

                # Mark as visiting
                state[course] = 1
                for next_course in graph[course]:
                    if not dfs(next_course):
                        return False
                
                state[course] = 2
                return True

            
            for c in range(numCourses):
                if not dfs(c):
                    return False
            return True