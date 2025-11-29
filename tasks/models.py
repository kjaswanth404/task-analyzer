# tasks/models.py
from django.db import models
from datetime import date, timedelta # Import date and timedelta for calculation

class Task(models.Model):
    title = models.CharField(max_length=200)
    due_date = models.DateField()
    importance = models.IntegerField(default=5)  # Scale 1-10
    estimated_hours = models.FloatField(default=1.0) 

    dependencies = models.JSONField(default=list, blank=True) 
    priority_score = models.IntegerField(default=0) 

    def calculate_priority_score(self):
        """Calculates the priority score based on the formula."""
        # 1. Importance Factor (Weight 5)
        importance_factor = self.importance * 5

        # 2. Urgency Factor (Days Until Due)
        today = date.today()
        # Calculate time difference in days. Use max(0, ...) to treat past dates as today.
        time_to_due = max(0, (self.due_date - today).days) 
        
        # Cap Days_Until_Due at 10 to limit its influence on the score
        days_until_due_capped = min(time_to_due, 10)
        # Urgency increases as days decrease
        urgency_factor = 10 - days_until_due_capped
        
        # 3. Effort Factor (Inversely related to effort)
        # Cap effort at 10 hours for the scoring formula
        estimated_hours_capped = min(self.estimated_hours, 10.0)
        # Effort factor increases as hours decrease
        effort_factor = 10 - estimated_hours_capped

        # Final Score
        # Note: Since estimated_hours is a FloatField, the score may be a float.
        # We will keep it as a float and let the database cast it back to IntegerField for storage.
        return importance_factor + urgency_factor + effort_factor

    def save(self, *args, **kwargs):
        """Overrides the save method to calculate priority score before saving."""
        # Calculate the score and assign it to the model field
        self.priority_score = self.calculate_priority_score()
        
        # Call the original save method
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title