class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # begin from the last element
        largest = arr[-1]
        for i in range(len(arr) - 2, -1, -1):
            this = arr[i]
            arr[i] = largest
            largest = max(largest, this)

        arr[-1] = -1
        return arr

        