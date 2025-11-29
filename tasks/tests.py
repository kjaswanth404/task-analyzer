# tasks/tests.py
from django.test import TestCase
from datetime import date, timedelta
from .models import Task

class TaskPriorityTest(TestCase):

    def test_01_highest_priority_case(self):
        """Tests a case where the priority score should be maximum (high importance, near due, low effort)."""
        # Tomorrow is the due date
        due_tomorrow = date.today() + timedelta(days=1)
        
        # Importance=10, Effort=1.0, DaysUntilDue=1
        # Expected Score: (10 * 5) + (10 - 1) + (10 - 1) = 50 + 9 + 9 = 68
        task = Task.objects.create(
            title="Urgent, Important Task",
            due_date=due_tomorrow,
            importance=10,
            estimated_hours=1.0
        )
        self.assertEqual(task.priority_score, 68)

    def test_02_lowest_priority_case(self):
        """Tests a case where the priority score should be minimum (low importance, far future, high effort)."""
        # 30 days away
        due_far = date.today() + timedelta(days=30)
        
        # Importance=1, Effort=10.0, DaysUntilDue=30 (capped at 10 for calculation)
        # DaysUntilDue Factor: (10 - 10) = 0
        # Effort Factor: (10 - 10) = 0
        # Expected Score: (1 * 5) + 0 + 0 = 5
        task = Task.objects.create(
            title="Low Priority Task",
            due_date=due_far,
            importance=1,
            estimated_hours=10.0
        )
        self.assertEqual(task.priority_score, 5)

    def test_03_average_case_rounding_and_caps(self):
        """Tests a balanced case and checks for handling of factors greater than 10 days."""
        # 15 days away (DaysUntilDue factor is capped at 10, so 10-10 = 0)
        due_mid = date.today() + timedelta(days=15)
        
        # Importance=5, Effort=5.0, DaysUntilDue=15 (treat as 10)
        # DaysUntilDue Factor: (10 - 10) = 0
        # Effort Factor: (10 - 5) = 5
        # Expected Score: (5 * 5) + 0 + 5 = 30
        task = Task.objects.create(
            title="Mid-Range Task",
            due_date=due_mid,
            importance=5,
            estimated_hours=5.0
        )
        self.assertEqual(task.priority_score, 30)