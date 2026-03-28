from django.contrib import admin
from .models import Student, Exam, Question, CheatingEvent, CheatingImage, CheatingAudio


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'assigned_exam', 'timestamp')
    search_fields = ('name', 'email')
    list_filter = ('assigned_exam',)


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('exam_name', 'is_active', 'timestamp')
    list_filter = ('is_active',)
    search_fields = ('exam_name',)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'exam')
    search_fields = ('question_text',)


@admin.register(CheatingEvent)
class CheatingEventAdmin(admin.ModelAdmin):
    list_display = ('student', 'event_type', 'timestamp')


@admin.register(CheatingImage)
class CheatingImageAdmin(admin.ModelAdmin):
    list_display = ('event', 'timestamp')


@admin.register(CheatingAudio)
class CheatingAudioAdmin(admin.ModelAdmin):
    list_display = ('event', 'timestamp')
