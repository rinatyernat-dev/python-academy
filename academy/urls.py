from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("leaderboard/", views.leaderboard, name="leaderboard"),
    path("topic/<slug:slug>/", views.topic_detail, name="topic_detail"),
    path("topic/<slug:slug>/quiz/", views.quiz, name="quiz"),
    path("topic/<slug:slug>/complete/", views.mark_complete, name="mark_complete"),
    path("editor/", views.code_editor, name="code_editor"),
    path("game/", views.game, name="game"),
    path("ai-teacher/", views.ai_teacher, name="ai_teacher"),
]
