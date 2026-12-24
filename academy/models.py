from django.conf import settings
from django.db import models


class Topic(models.Model):
    title = models.CharField(max_length=180, verbose_name="Тақырып атауы")
    slug = models.SlugField(unique=True, verbose_name="Сілтеме атауы")
    description = models.TextField(verbose_name="Қысқаша сипаттама")
    content = models.TextField(blank=True, verbose_name="Сабақ түсіндірмесі")
    video_url = models.URLField(blank=True, verbose_name="Видеоның embed сілтемесі")
    order = models.PositiveIntegerField(default=1, verbose_name="Реті")
    is_published = models.BooleanField(default=True, verbose_name="Жарияланды")

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Сабақ тақырыбы"
        verbose_name_plural = "Сабақ тақырыптары"

    def __str__(self):
        return self.title


class Question(models.Model):
    ANSWER_CHOICES = [("A", "A"), ("B", "B"), ("C", "C"), ("D", "D")]
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="questions", verbose_name="Тақырып")
    text = models.TextField(verbose_name="Сұрақ")
    choice_a = models.CharField(max_length=500, verbose_name="A жауабы")
    choice_b = models.CharField(max_length=500, verbose_name="B жауабы")
    choice_c = models.CharField(max_length=500, verbose_name="C жауабы")
    choice_d = models.CharField(max_length=500, verbose_name="D жауабы")
    correct_answer = models.CharField(max_length=1, choices=ANSWER_CHOICES, verbose_name="Дұрыс жауап")
    explanation = models.TextField(blank=True, verbose_name="Түсіндірме")
    order = models.PositiveIntegerField(default=1, verbose_name="Сұрақ реті")

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Тест сұрағы"
        verbose_name_plural = "Тест сұрақтары"

    def __str__(self):
        return f"{self.topic.title}: {self.text[:60]}"


class QuizAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="quiz_attempts")
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="attempts")
    score = models.PositiveIntegerField(default=0)
    total = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Тест нәтижесі"
        verbose_name_plural = "Тест нәтижелері"

    def __str__(self):
        return f"{self.user} — {self.topic}: {self.score}/{self.total}"


class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lesson_progress")
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="progress_records")
    completed = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("user", "topic")
        verbose_name = "Оқу барысы"
        verbose_name_plural = "Оқу барысы"

    def __str__(self):
        return f"{self.user} — {self.topic}"
