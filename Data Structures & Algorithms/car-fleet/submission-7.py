class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #TODO write checks for edge cases/null contraints
        if not target or not position: return 0
        count = 0
        z = sorted(zip(position, speed), key=lambda x: x[0])
        timings = [(target-p)/s for p,s in z]
        maxTime = -1
        for i in range(len(timings)-1, -1, -1):
            if timings[i] > maxTime:
                count+=1
                maxTime = timings[i]
        return count

            