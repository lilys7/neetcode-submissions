class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        preMax = arr[0]
        for i in range(len(arr)-1):
            if arr[i] == preMax:
                preMax = max(arr[(i+1):])
                arr[i] = preMax
            else:
                arr[i] = preMax
        arr[-1] = -1
        return arr
