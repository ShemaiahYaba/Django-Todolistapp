from django.test import TestCase
from .models import Task

class TaskModelTest(TestCase):
    def test_create_task(self):
        task = Task.objects.create(title="Learn Django")
        self.assertEqual(task.title, "Learn Django")
        self.assertFalse(task.is_completed)
        self.assertEqual(Task.objects.count(), 1)

    def test_str_method(self):
        task = Task.objects.create(title="Check __str__")
        self.assertEqual(str(task), "Check __str__")
