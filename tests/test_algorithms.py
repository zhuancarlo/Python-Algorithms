import tempfile,unittest
from pathlib import Path
from algorithms.basics import digit_sum,to_binary,vowel_count,max_index
from algorithms.sorting import bubble_sort
from algorithms.searching import binary_search
from algorithms.matrices import transpose,diagonal_sum
from algorithms.recursion import factorial,power,recursive_digit_sum
from algorithms.graphs import bfs
from algorithms.files import sum_numbers
class Tests(unittest.TestCase):
    def test_basics(self):
        self.assertEqual(digit_sum(-987),24)
        self.assertEqual(to_binary(13),"1101")
        self.assertEqual(vowel_count("Algorithm"),3)
        self.assertEqual(max_index([2,5,1]),1)
    def test_sort_search(self):
        self.assertEqual(bubble_sort([9,4,7,2,1,6]),[1,2,4,6,7,9])
        self.assertEqual(binary_search([1,2,4,6],4),2)
        self.assertEqual(binary_search([],4),-1)
    def test_matrices(self):
        self.assertEqual(transpose([[2,4,6],[1,3,5]]),[[2,1],[4,3],[6,5]])
        self.assertEqual(diagonal_sum([[3,5,2],[7,4,8],[1,6,9]],True),7)
    def test_recursion(self):
        self.assertEqual(factorial(5),120)
        self.assertEqual(power(2,10),1024)
        self.assertEqual(recursive_digit_sum(384),15)
    def test_bfs(self):
        self.assertEqual(bfs({"A":["B","C"],"B":["A","D"],"C":["D"]},"A"),["A","B","C","D"])
    def test_files(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"sample.txt";f.write_text("3\n4\n")
            self.assertEqual(sum_numbers(f),7)

class TestFirstOccurrence(unittest.TestCase):
    def test_duplicates_and_absence(self):
        from algorithms.searching import first_occurrence
        self.assertEqual(first_occurrence([1, 2, 2, 2, 3], 2), 1)
        self.assertEqual(first_occurrence([], 2), -1)
        self.assertEqual(first_occurrence([1, 2, 4], 3), -1)
        self.assertEqual(first_occurrence([1, 2, 4], 4), 2)
