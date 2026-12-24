from django.core.management.base import BaseCommand, CommandError
from academy.models import Topic


VIDEO_LINKS = [
    ("python-kirispe", "https://www.youtube.com/embed/kHX4UTgli58"),
    ("print", "https://www.youtube.com/embed/39SDlZn-VV0"),
    ("aiynymalylar", "https://www.youtube.com/embed/XgkCpxi5L-Q"),
    ("malimet-tipteri", "https://www.youtube.com/embed/tB0HtApl1TI"),
]


class Command(BaseCommand):
    help = "Алғашқы төрт Python сабағына YouTube видеоларын қосады"

    def handle(self, *args, **options):
        missing = []
        updated = []

        for slug, video_url in VIDEO_LINKS:
            try:
                topic = Topic.objects.get(slug=slug)
            except Topic.DoesNotExist:
                missing.append(slug)
                continue

            topic.video_url = video_url
            topic.save(update_fields=["video_url"])
            updated.append(topic.title)

        if missing:
            names = ", ".join(missing)
            raise CommandError(
                "Кейбір сабақтар табылмады: " + names + ". "
                "Сабақтардың slug мәндерін тексеріңіз. Табылған сабақтардың видеолары жаңартылды."
            )

        self.stdout.write(self.style.SUCCESS("Дайын! Алғашқы төрт сабаққа видео сілтемелері қосылды:"))
        for index, title in enumerate(updated, start=1):
            self.stdout.write(f"{index}. {title}")
        self.stdout.write("Видео сілтемелері embed форматында сақталды.")
        self.stdout.write("Сабақ мәтіндері, тесттер және оқушы нәтижелері өзгертілген жоқ.")
