from django.core.management.base import BaseCommand
from lessons.models import Lesson, LessonContent, Assignment
from courses.models import Course, Category
from datetime import datetime, timedelta
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = "Create Software Development courses with lessons, unique YouTube videos, and assignments"

    def handle(self, *args, **kwargs):
        # Get Software Development category
        category, _ = Category.objects.get_or_create(name="Software Development")

        # Select an instructor
        instructor = User.objects.first()

        # Courses to create
        courses_data = [
            {
                "title": "Full-Stack Web Development",
                "description": "Learn to build full-stack web applications with modern technologies.",
                "price": 79.99,
                "videos": [
                    "https://www.youtube.com/watch?v=0RIiNWV-6t8",
                    "https://www.youtube.com/watch?v=Ke90Tje7VS0",
                    "https://www.youtube.com/watch?v=w7ejDZ8SWv8",
                    "https://www.youtube.com/watch?v=SBvmnHTQIPY",
                    "https://www.youtube.com/watch?v=DLX62G4lc44"
                ]
            },
            {
                "title": "Python Automation Scripts",
                "description": "Automate everyday tasks and workflows using Python scripts.",
                "price": 39.99,
                "videos": [
                    "https://www.youtube.com/watch?v=Kp4Mvapo5kc",
                    "https://www.youtube.com/watch?v=1F_OgqRuSdI",
                    "https://www.youtube.com/watch?v=wgXJqKXKxC0",
                    "https://www.youtube.com/watch?v=1lxrb_ezP-g",
                    "https://www.youtube.com/watch?v=VchuKL44s6E"
                ]
            },
            {
                "title": "React & API Integration",
                "description": "Master React and connect it to APIs for dynamic web applications.",
                "price": 59.99,
                "videos": [
                    "https://www.youtube.com/watch?v=Ke90Tje7VS0",
                    "https://www.youtube.com/watch?v=4UZrsTqkcW4",
                    "https://www.youtube.com/watch?v=w7ejDZ8SWv8",
                    "https://www.youtube.com/watch?v=dGcsHMXbSOA",
                    "https://www.youtube.com/watch?v=I6ypD7qv3Z8"
                ]
            },
        ]

        for course_info in courses_data:
            # Create or get course
            course, _ = Course.objects.get_or_create(
                title=course_info["title"],
                defaults={
                    "category": category,
                    "description": course_info["description"],
                    "price": course_info["price"],
                    "instructor": instructor,
                    "published_status": True
                }
            )

            # Delete old lessons and assignments
            course.lesson_set.all().delete()
            course.assignments.all().delete()

            # Add lessons with unique video links
            for idx, video_url in enumerate(course_info["videos"], start=1):
                lesson_title = f"{course.title} - Lesson {idx}"
                lesson_desc = f"This lesson covers part {idx} of {course.title}."
                
                lesson = Lesson.objects.create(
                    course=course,
                    title=lesson_title,
                    order=idx,
                    published=True
                )

                LessonContent.objects.create(
                    lesson=lesson,
                    description=lesson_desc,
                    video_url=video_url,
                    document=""
                )

            # Create a unique assignment for each course
            Assignment.objects.create(
                course=course,
                title=f"{course.title} - Capstone Project",
                description=f"Complete a project applying the skills learned in {course.title}.",
                due_date=datetime.now() + timedelta(days=10)
            )

            self.stdout.write(self.style.SUCCESS(f"✅ {course.title} created with lessons and videos"))
