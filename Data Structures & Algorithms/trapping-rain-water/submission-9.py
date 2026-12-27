class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        
        l, r = 0, len(height) - 1
        leftMax = height[l]
        rightMax = height[r]
        res = 0
        
        while l < r:
            if leftMax <= rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                water = leftMax - height[l]
                res += water
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                water = rightMax - height[r]
                res += water
        return res