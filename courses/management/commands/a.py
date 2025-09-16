from django.core.management.base import BaseCommand
from lessons.models import Lesson, LessonContent, Assignment
from courses.models import Course, Category
from datetime import datetime, timedelta
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = "Create Rean IT course with lessons, YouTube videos, and assignment"

    def handle(self, *args, **kwargs):
        # Get or create the Rean IT category
        category, _ = Category.objects.get_or_create(name="Rean IT")

        # Select an instructor (first user for demo)
        instructor = User.objects.first()

        # Create or get Rean IT course
        reanit_course, _ = Course.objects.get_or_create(
            title="Rean IT Course",
            defaults={
                "category": category,
                "description": "Comprehensive IT course covering networking, programming, and system administration.",
                "price": 59.99,
                "instructor": instructor,
                "published_status": True
            }
        )

        # Remove old lessons and assignments
        reanit_course.lesson_set.all().delete()
        reanit_course.assignments.all().delete()

        # Lessons with unique YouTube videos
        lessons_data = [
            ("Lesson 1 - Introduction to IT", "Overview of IT, career paths, and fundamental concepts.", "https://www.youtube.com/watch?v=1abcDEFghI1"),
            ("Lesson 2 - Networking Basics", "Learn about networks, protocols, and connectivity.", "https://www.youtube.com/watch?v=2abcDEFghI2"),
            ("Lesson 3 - Programming Fundamentals", "Introduction to Python and basic programming concepts.", "https://www.youtube.com/watch?v=3abcDEFghI3"),
            ("Lesson 4 - Operating Systems", "Understand OS concepts, installation, and file systems.", "https://www.youtube.com/watch?v=4abcDEFghI4"),
            ("Lesson 5 - System Administration", "Learn basic system administration tasks and commands.", "https://www.youtube.com/watch?v=5abcDEFghI5"),
            ("Lesson 6 - Cybersecurity Essentials", "Introduction to security concepts and best practices.", "https://www.youtube.com/watch?v=6abcDEFghI6"),
        ]

        # Create lessons and content
        for idx, (title, description, video_url) in enumerate(lessons_data, start=1):
            lesson = Lesson.objects.create(
                course=reanit_course,
                title=title,
                order=idx,
                published=True
            )
            LessonContent.objects.create(
                lesson=lesson,
                description=description,
                video_url=video_url,
                document=""  # Optional: add documents if needed
            )

        # Create an assignment
        Assignment.objects.create(
            course=reanit_course,
            title="Rean IT Capstone Project",
            description="Apply what you've learned in the Rean IT course to a practical project.",
            due_date=datetime.now() + timedelta(days=10)
        )

        self.stdout.write(self.style.SUCCESS("✅ Rean IT course with lessons and YouTube videos created successfully!"))
