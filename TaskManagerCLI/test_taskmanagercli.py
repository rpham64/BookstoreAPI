import unittest
from taskmanagercli import InMemoryTaskManager, Priority, Task


class TestInMemoryTaskManager(unittest.TestCase):

    def setUp(self):
        self.manager = InMemoryTaskManager()

    def test_add_single_task(self):
        self.manager.add("Write tests", Priority.HIGH)
        self.assertEqual(len(self.manager.tasks), 1)
        task = self.manager.tasks[0]
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Write tests")
        self.assertEqual(task.priority, Priority.HIGH)
        self.assertFalse(task.done)

    def test_add_auto_increments_id(self):
        self.manager.add("Task one")
        self.manager.add("Task two")
        self.assertEqual(self.manager.tasks[0].id, 1)
        self.assertEqual(self.manager.tasks[1].id, 2)

    def test_add_default_priority_is_medium(self):
        self.manager.add("Task one")
        self.assertEqual(self.manager.tasks[0].priority, Priority.MEDIUM)

    def test_complete_marks_task_done(self):
        self.manager.add("Write tests", Priority.HIGH)
        self.manager.complete(1)
        self.assertTrue(self.manager.tasks[0].done)

    def test_complete_nonexistent_id_does_nothing(self):
        self.manager.add("Write tests")
        self.manager.complete(99)
        self.assertFalse(self.manager.tasks[0].done)

    def test_list_tasks_returns_all(self):
        self.manager.add("Task one")
        self.manager.add("Task two")
        self.manager.complete(1)
        tasks = self.manager.list_tasks()
        self.assertEqual(len(tasks), 2)

    def test_list_tasks_only_pending(self):
        self.manager.add("Task one")
        self.manager.add("Task two")
        self.manager.complete(1)
        pending = self.manager.list_tasks(only_pending=True)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].title, "Task two")

    def test_stats_empty(self):
        total, done_count, pending_count = self.manager.stats()
        self.assertEqual(total, 0)
        self.assertEqual(done_count, 0)
        self.assertEqual(pending_count, 0)

    def test_stats_with_tasks(self):
        self.manager.add("Task one")
        self.manager.add("Task two")
        self.manager.complete(1)
        total, done_count, pending_count = self.manager.stats()
        self.assertEqual(total, 2)
        self.assertEqual(done_count, 1)
        self.assertEqual(pending_count, 1)


if __name__ == '__main__':
    unittest.main()