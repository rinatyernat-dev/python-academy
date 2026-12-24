import requests
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import SignUpForm
from .models import LessonProgress, QuizAttempt, Topic


def home(request):
    topics = Topic.objects.filter(is_published=True)
    return render(request, "academy/home.html", {"topics": topics})


def topic_detail(request, slug):
    topic = get_object_or_404(Topic, slug=slug, is_published=True)
    question_count = topic.questions.count()
    completed = False
    if request.user.is_authenticated:
        progress = LessonProgress.objects.filter(user=request.user, topic=topic).first()
        completed = bool(progress and progress.completed)
    return render(request, "academy/topic_detail.html", {
        "topic": topic,
        "question_count": question_count,
        "completed": completed,
    })


@login_required
def quiz(request, slug):
    topic = get_object_or_404(Topic, slug=slug, is_published=True)
    questions = list(topic.questions.all()[:20])
    if len(questions) < 20:
        return render(request, "academy/quiz.html", {
            "topic": topic,
            "questions": questions,
            "not_enough": True,
            "question_count": len(questions),
        })

    if request.method == "POST":
        score = 0
        answers = {}
        for question in questions:
            selected = request.POST.get(f"q_{question.id}", "")
            answers[question.id] = selected
            if selected == question.correct_answer:
                score += 1
        attempt = QuizAttempt.objects.create(
            user=request.user, topic=topic, score=score, total=len(questions)
        )
        if score >= 14:  # 70% of a 20-question quiz
            LessonProgress.objects.update_or_create(
                user=request.user, topic=topic, defaults={"completed": True}
            )
        return render(request, "academy/quiz_result.html", {
            "topic": topic,
            "score": score,
            "total": len(questions),
            "attempt": attempt,
            "passed": score >= 14,
        })

    return render(request, "academy/quiz.html", {
        "topic": topic,
        "questions": questions,
        "not_enough": False,
        "question_count": len(questions),
    })


@login_required
@require_POST
def mark_complete(request, slug):
    topic = get_object_or_404(Topic, slug=slug, is_published=True)
    LessonProgress.objects.update_or_create(
        user=request.user, topic=topic, defaults={"completed": True}
    )
    messages.success(request, "Сабақ аяқталды деп белгіленді!")
    return redirect("topic_detail", slug=slug)


@login_required
def dashboard(request):
    progress = LessonProgress.objects.filter(user=request.user, completed=True).select_related("topic")
    attempts = QuizAttempt.objects.filter(user=request.user).select_related("topic")[:10]
    total_topics = Topic.objects.filter(is_published=True).count()
    return render(request, "academy/dashboard.html", {
        "progress": progress,
        "attempts": attempts,
        "total_topics": total_topics,
    })


def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("dashboard")
    return render(request, "registration/signup.html", {"form": form})


def code_editor(request):
    return render(request, "academy/editor.html")


def game(request):
    return render(request, "academy/game.html")


@login_required
def ai_teacher(request):
    answer = ""
    error = ""
    question = ""
    if request.method == "POST":
        question = request.POST.get("question", "").strip()
        if not question:
            error = "Сұрағыңды жаз."
        elif len(question) > 2000:
            error = "Сұрақ 2000 таңбадан аспауы керек."
        else:
            try:
                response = requests.post(
                    "http://localhost:11434/api/chat",
                    json={
                        "model": "qwen2.5:3b",
                        "stream": False,
                        "messages": [
                            {
                                "role": "system",
                                "content": (
                                    "Сен Python үйрететін қазақ тіліндегі мұғалімсің. "
                                    "Жаңадан бастаған оқушыға қарапайым тілмен түсіндір. "
                                    "Дайын жауапты ғана бермей, қадамдарын және код мысалын көрсет. "
                                    "Сұрақ Python-ға қатысы болмаса, сыпайы түрде Python тақырыбына қайтар."
                                ),
                            },
                            {"role": "user", "content": question},
                        ],
                    },
                    timeout=90,
                )
                response.raise_for_status()
                answer = response.json().get("message", {}).get("content", "Жауап бос келді.")
            except requests.RequestException:
                error = (
                    "AI серверіне қосыла алмадық. Ollama орнатылғанын, іске қосылғанын "
                    "және qwen2.5:3b моделінің жүктелгенін тексер. Нұсқаулық README файлында."
                )
    return render(request, "academy/ai_teacher.html", {
        "answer": answer,
        "error": error,
        "question": question,
    })


def leaderboard(request):
    learners = list(User.objects.filter(is_active=True))
    for learner in learners:
        learner.total_score = QuizAttempt.objects.filter(user=learner).aggregate(total=Sum("score"))["total"] or 0
        learner.completed_count = LessonProgress.objects.filter(user=learner, completed=True).count()
    learners.sort(key=lambda learner: (learner.total_score, learner.completed_count), reverse=True)
    return render(request, "academy/leaderboard.html", {"learners": learners[:50]})
