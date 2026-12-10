class Solution:
    def god(self,arr,low,high,key):
        if low > high:
            return -1
        mid = low + (high - low)//2
        if arr[mid] == key:
            return mid
        if arr[low] <= arr[mid]: #this side is sorted
            if arr[low] <= key < arr[mid]:
                return self.god(arr,low,mid-1,key)
            else:
                return self.god(arr,mid + 1,high,key)
        else:
            if arr[mid] < key <= arr[high]:
                return self.god(arr,mid + 1,high,key)
            else:
                return self.god(arr,low,mid-1,key)
    def search(self, nums: list[int], target: int) -> int:
        return self.god(nums,0,len(nums)-1,target)