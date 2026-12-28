class Solution(object):
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * n

        for i in range(n):
            v = lights[i]

            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1

                if right + 1 < n:
                    diff[right + 1] -= 1

        count = 0
        ans = 0
        total = 0
        for x in diff:
            total += x

            if total == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3
        return ans