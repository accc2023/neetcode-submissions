class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        left = 0
        window_sum = 0
        max_window_sum = 0
        satisfied = 0
        for right in range(len(customers)):
            if grumpy[right]:
                window_sum += customers[right]
            else:
                satisfied += customers[right]
            
            if right - left + 1 > minutes:
                if grumpy[left]:
                    window_sum -= customers[left]
                left += 1
            max_window_sum = max(max_window_sum, window_sum)
        return max_window_sum + satisfied

        