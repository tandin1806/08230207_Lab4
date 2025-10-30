from django.db import models

# Model for Learning Journey steps
class LearningJourney(models.Model):
    title = models.CharField(max_length=100)        # Step title
    description = models.TextField()                # Step details
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Model for About Me profile
class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class AboutMe(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    bio = models.TextField(blank=True, null=True)
    skills = models.TextField(blank=True)       # Add this
    fun_fact = models.TextField(blank=True)     # Add this

    def __str__(self):
        return self.name

