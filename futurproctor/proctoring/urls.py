from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

from .views import (
    home,
    registration,
    login,
    video_feed,
    dashboard,
    exam_submission_success,
    exam,
    submit_exam,
    result,
    record_tab_switch,
    get_warning,
    add_question,
    admin_dashboard,
    report_page,
    download_report,
    start_exam,
)

urlpatterns = [

    # ------------------ Public ------------------
    path('', home, name='home'),
    path('registration/', registration, name='registration'),
    path('login/', login, name='login'),
    path('logout/', views.logout, name='logout'),

    # ------------------ Student ------------------
    path('dashboard/', dashboard, name='dashboard'),
    path('exam/', exam, name='exam'),
    path('exam/db/<int:exam_id>/', views.start_exam, name='start_exam'),
    path('submit_exam/', submit_exam, name='submit_exam'),
    path('exam_submission_success/', exam_submission_success, name='exam_submission_success'),
    path('result/', result, name='result'),

    # ------------------ Proctoring ------------------
    path('video_feed/', video_feed, name='video_feed'),
    path('record_tab_switch/', record_tab_switch, name='record_tab_switch'),
    path('get_warning/', get_warning, name='get_warning'),
    path('proctor_notifications/', views.proctor_notifications, name='proctor_notifications'),

    # ------------------ Admin (CUSTOM) ------------------
    path('admin_login/', views.admin_login, name='admin_login'),   # ✅ NEW
    path('admin_dashboard/', admin_dashboard, name='admin_dashboard'),
    path('admin_dashboard/add_question/', add_question, name='add_question'),
    path('report_page/<int:student_id>/', report_page, name='report_page'),
    path('download_report/<int:student_id>/', download_report, name='download_report'),
    path('admin_dashboard/edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('admin_dashboard/delete/<int:student_id>/', views.delete_student, name='delete_student'),
    path('admin_dashboard/create_exam/', views.create_exam, name='create_exam'),
    path('view_questions/<int:exam_id>/', views.view_questions, name='view_questions'),
    path("assign_exam/<int:exam_id>/", views.assign_exam, name="assign_exam"),
    path('delete_exam/<int:exam_id>/', views.delete_exam, name='delete_exam'),
    path('admin_dashboard/delete_exam/<int:exam_id>/',views.delete_exam,name='delete_exam'),
    path("video_feed/", views.video_feed, name="video_feed"),




] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
