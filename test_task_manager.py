import unittest
from task_manager import TaskManager

class TestTaskManager(unittest.TestCase):

    def test_add_task(self):
        manager = TaskManager()
        manager.add_task("Test Task")
        self.assertEqual(len(manager.tasks), 1)

    def test_complete_task(self):
        manager = TaskManager()
        manager.add_task("Test Task")
        manager.complete_task(0)
        self.assertTrue(manager.tasks[0].completed)


if __name__ == "__main__":
    unittest.main()