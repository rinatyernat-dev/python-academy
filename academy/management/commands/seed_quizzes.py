import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from academy.models import Question, Topic


class Command(BaseCommand):
    help = "22 Python тақырыбына 440 қазақша тест сұрағын енгізеді (әр тақырыпқа 20)."

    def handle(self, *args, **options):
        data_path = Path(__file__).with_name("quiz_bank_kk.json")
        try:
            bank = json.loads(data_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise CommandError(f"Тест деректерін оқу мүмкін болмады: {exc}")

        created = 0
        updated = 0
        missing = []
        total = 0

        with transaction.atomic():
            for slug, questions in bank.items():
                topic = Topic.objects.filter(slug=slug).first()
                if topic is None:
                    missing.append(slug)
                    continue
                if len(questions) != 20:
                    raise CommandError(f"{slug}: 20 сұрақ болуы керек, табылғаны: {len(questions)}")

                for item in questions:
                    defaults = {
                        "text": item["text"],
                        "choice_a": item["choice_a"],
                        "choice_b": item["choice_b"],
                        "choice_c": item["choice_c"],
                        "choice_d": item["choice_d"],
                        "correct_answer": item["correct_answer"],
                        "explanation": item["explanation"],
                    }
                    _, was_created = Question.objects.update_or_create(
                        topic=topic,
                        order=item["order"],
                        defaults=defaults,
                    )
                    if was_created:
                        created += 1
                    else:
                        updated += 1
                    total += 1

        self.stdout.write(self.style.SUCCESS(
            f"Дайын! {total} сұрақ өңделді: {created} жаңа, {updated} жаңартылды."
        ))
        for slug in missing:
            self.stdout.write(self.style.WARNING(f"Тақырып табылмады: {slug}"))
        self.stdout.write(self.style.SUCCESS("Әр табылған тақырыпқа 20 сұрақтан енгізілді."))
        self.stdout.write("Ескерту: сұрақтардың 1–20 реттік нөмірлері осы жинақпен жаңартылады; видео, сабақ мәтіні және оқушы нәтижелері өзгермейді.")
