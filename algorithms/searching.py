def binary_search(values,target):
    left,right=0,len(values)-1
    while left<=right:
        mid=(left+right)//2
        if values[mid]==target:return mid
        if values[mid]<target:left=mid+1
        else:right=mid-1
    return -1

def first_occurrence(values, target):
    """Return the first matching index in sorted values, or -1."""
    left, right = 0, len(values)
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left if left < len(values) and values[left] == target else -1
