
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import unittest
from todo.priority import Priority

class TestPriority(unittest.TestCase):
    def test_priority_values(self):
        self.assertEqual(Priority.NORMAL, 0)
        self.assertEqual(Priority.IMPORTANT, 1)
        self.assertEqual(Priority.CRITICAL, 2)  

    def test_priority_names(self):
        self.assertEqual(Priority.NORMAL.name, "NORMAL")
        self.assertEqual(Priority.IMPORTANT.name, "IMPORTANT")
        self.assertEqual(Priority.CRITICAL.name, "CRITICAL")    

    

if __name__ == "__main__":
    
    unittest.main()