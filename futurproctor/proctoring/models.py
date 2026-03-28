# models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import pytz
from django.core.files.base import ContentFile
from datetime import datetime  

# =========================
# TIMEZONE CONFIG
# =========================

NEPAL_TZ = pytz.timezone('Asia/Kathmandu')

def get_nepal_time():
    return timezone.now().astimezone(NEPAL_TZ)

def get_nepal_time_str():
    return get_nepal_time().strftime('%Y-%m-%d %I:%M:%S %p %Z')

# =========================
# STUDENT MODEL
# =========================

class Student(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student',
        null=True,
        blank=True
    )
    name = models.CharField(max_length=255)
    address = models.TextField(null=True, blank=True)
    email = models.EmailField(unique=True)
    photo = models.ImageField(upload_to='student_photos/')
    face_encoding = models.JSONField(null=True, blank=True)
    timestamp = models.DateTimeField(default=datetime.now)
    feedback = models.TextField(null=True, blank=True, max_length=1000)

    def __str__(self):
        return self.name

# =========================
# EXAM MODEL
# =========================

class Student(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='student',
        null=True,
        blank=True
    )
    name = models.CharField(max_length=255)
    address = models.TextField(null=True, blank=True)
    email = models.EmailField(unique=True)
    photo = models.ImageField(upload_to='student_photos/')
    face_encoding = models.JSONField(null=True, blank=True)

    # ✅ ADD THIS
    assigned_exam = models.ForeignKey(
        'Exam',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_students'
    )

    timestamp = models.DateTimeField(default=timezone.now)
    feedback = models.TextField(null=True, blank=True, max_length=1000)

    def __str__(self):
        return self.name

    def calculate_percentage(self):
        if self.total_questions and self.total_questions > 0:
            self.percentage_score = round(
                (self.correct_answers / self.total_questions) * 100, 2
            )
        else:
            self.percentage_score = 0.0
        self.save()

    def __str__(self):
        return f"{self.exam_name} - {self.student.name if self.student else 'No Student'}"
    
class Exam(models.Model):
    exam_name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=False)
    total_questions = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    timestamp = models.DateTimeField(default=timezone.now)
    status = models.CharField(
        max_length=50,
        choices=[
            ('ongoing', 'Ongoing'),
            ('completed', 'Completed'),
            ('cancelled', 'Cancelled')
        ],
        default='ongoing'
    )
    percentage_score = models.FloatField(null=True, blank=True)

    def __str__(self):
        return self.exam_name


# =========================
# ✅ QUESTION MODEL (NEW)
# =========================

class Question(models.Model):
    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name='questions'
    )
    question_text = models.TextField()

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_option = models.CharField(
        max_length=1,
        choices=[
            ('A', 'Option A'),
            ('B', 'Option B'),
            ('C', 'Option C'),
            ('D', 'Option D'),
        ]
    )

    def __str__(self):
        return f"{self.question_text[:60]}..."

# =========================
# CHEATING EVENT MODEL
# =========================

class CheatingEvent(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='cheating_events',
        blank=True,
        null=True
    )
    cheating_flag = models.BooleanField(default=False)
    event_type = models.CharField(max_length=50, blank=True, null=True)
    timestamp = models.DateTimeField(default=datetime.now)
    detected_objects = models.JSONField(default=list)
    tab_switch_count = models.IntegerField(default=0)

# =========================
# CHEATING IMAGE MODEL
# =========================

class CheatingImage(models.Model):
    event = models.ForeignKey(
        CheatingEvent,
        on_delete=models.CASCADE,
        related_name='cheating_images'
    )
    image = models.ImageField(upload_to='cheating_images/')
    timestamp = models.DateTimeField(default=datetime.now)

# =========================
# CHEATING AUDIO MODEL
# =========================

class CheatingAudio(models.Model):
    event = models.ForeignKey(
        CheatingEvent,
        on_delete=models.CASCADE,
        related_name='cheating_audios'
    )
    audio = models.FileField(upload_to='cheating_audios/', blank=True, null=True)
    timestamp = models.DateTimeField(default=datetime.now)
