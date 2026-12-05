class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        # Monotonic decreasing deque storing INDICES (not values) so we can
        # check when the largest element falls out of the window's left edge.
        # Invariant: nums[q[0]] >= nums[q[1]] >= ... >= nums[q[-1]]
        q = deque()
        l = r = 0

        while r < len(nums):
            # 1. Maintain monotonic decreasing order:
            # Any element currently in the deque that is smaller than nums[r]
            # can NEVER be the max for this window or any future window (since
            # nums[r] is both larger and stays in the window longer). Pop them.
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # 2. Evict out-of-bounds maximum from the front:
            # If the index of the current maximum (q[0]) has fallen behind
            # the window's left boundary `l`, remove it from the left.
            if l > q[0]:
                q.popleft()

            # 3. Record window maximum once the first window reaches size `k`:
            # Before r reaches k - 1, we're still building the initial window.
            # Once (r + 1) >= k, q[0] holds the index of the current window's max.
            if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1  # Slide left edge forward for the next window

            # 4. Expand the window's right edge
            r += 1

        return output