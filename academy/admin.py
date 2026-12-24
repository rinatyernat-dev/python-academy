from django.contrib import admin
from .models import LessonProgress, Question, QuizAttempt, Topic


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 20
    fields = (
        "order",
        "text",
        "choice_a",
        "choice_b",
        "choice_c",
        "choice_d",
        "correct_answer",
        "explanation",
    )


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = (
        "order",
        "title",
        "is_published",
        "question_count",
    )

    list_display_links = ("title",)

    list_editable = ("order", "is_published")

    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [QuestionInline]

    @admin.display(description="Тест сұрақтары")
    def question_count(self, obj):
        return obj.questions.count()


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("topic", "order", "text", "correct_answer")
    list_filter = ("topic", "correct_answer")
    search_fields = ("text",)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "topic",
        "score",
        "total",
        "created_at",
    )
    list_filter = ("topic", "created_at")


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "topic", "completed", "updated_at")
    list_filter = ("completed", "topic")