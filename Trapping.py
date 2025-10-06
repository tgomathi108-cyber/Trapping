def trap(height):
    if not height:
        return 0
    
    left, right = 0, len(height) - 1
    max_left, max_right = height[left], height[right]
    water = 0
    
    while left < right:
        if height[left] < height[right]:
            left += 1
            max_left = max(max_left, height[left])
            water += max_left - height[left]
        else:
            right -= 1
            max_right = max(max_right, height[right])
            water += max_right - height[right]
    
    return water

height = [0,1,0,2,1,0,1,3,2,1,2,1]
print(trap(height)) 
