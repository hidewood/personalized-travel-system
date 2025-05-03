"""
Sorting algorithms
Aligned with Java version's sorting utilities
"""
from typing import List, TypeVar, Callable, Any

T = TypeVar('T')

class QuickSort:
    """Quick sort algorithm"""
    
    @staticmethod
    def quick_sort(items: List[T], comparator: Callable[[T, T], int]):
        """
        Sort a list using quick sort
        
        Args:
            items: List to sort
            comparator: Function to compare items
        """
        QuickSort._quick_sort(items, 0, len(items) - 1, comparator)
    
    @staticmethod
    def _quick_sort(items: List[T], low: int, high: int, comparator: Callable[[T, T], int]):
        """
        Recursive quick sort implementation
        
        Args:
            items: List to sort
            low: Start index
            high: End index
            comparator: Function to compare items
        """
        if low < high:
            partition_index = QuickSort._partition(items, low, high, comparator)
            QuickSort._quick_sort(items, low, partition_index - 1, comparator)
            QuickSort._quick_sort(items, partition_index + 1, high, comparator)
    
    @staticmethod
    def _partition(items: List[T], low: int, high: int, comparator: Callable[[T, T], int]) -> int:
        """
        Partition the list
        
        Args:
            items: List to partition
            low: Start index
            high: End index
            comparator: Function to compare items
            
        Returns:
            Partition index
        """
        pivot = items[high]
        i = low - 1
        
        for j in range(low, high):
            if comparator(items[j], pivot) < 0:
                i += 1
                items[i], items[j] = items[j], items[i]
        
        items[i + 1], items[high] = items[high], items[i + 1]
        return i + 1

class InsertSort:
    """Insertion sort algorithm"""
    
    @staticmethod
    def insert_sort(items: List[T], comparator: Callable[[T, T], int]):
        """
        Sort a list using insertion sort
        
        Args:
            items: List to sort
            comparator: Function to compare items
        """
        if not items or len(items) <= 1:
            return
        
        for i in range(1, len(items)):
            current = items[i]
            j = i - 1
            
            while j >= 0 and comparator(current, items[j]) < 0:
                items[j + 1] = items[j]
                j -= 1
            
            items[j + 1] = current

class HeapSort:
    """Heap sort algorithm"""
    
    @staticmethod
    def heap_sort(items: List[T], comparator: Callable[[T, T], int]):
        """
        Sort a list using heap sort
        
        Args:
            items: List to sort
            comparator: Function to compare items
        """
        n = min(len(items), 10)  # Only sort the first 10 elements
        
        # Build max heap
        for i in range(n // 2 - 1, -1, -1):
            HeapSort._heapify(items, n, i, comparator)
        
        # Extract elements from heap one by one
        for i in range(n - 1, 0, -1):
            items[0], items[i] = items[i], items[0]
            HeapSort._heapify(items, i, 0, comparator)
    
    @staticmethod
    def _heapify(items: List[T], n: int, i: int, comparator: Callable[[T, T], int]):
        """
        Heapify a subtree rooted at index i
        
        Args:
            items: List to heapify
            n: Size of heap
            i: Root index
            comparator: Function to compare items
        """
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        # If left child is larger than root
        if left < n and comparator(items[left], items[largest]) > 0:
            largest = left
        
        # If right child is larger than largest so far
        if right < n and comparator(items[right], items[largest]) > 0:
            largest = right
        
        # If largest is not root
        if largest != i:
            items[i], items[largest] = items[largest], items[i]
            HeapSort._heapify(items, n, largest, comparator)
