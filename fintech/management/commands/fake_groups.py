from django.core.management.base import BaseCommand
from faker import Faker
from fintech.models import Teacher, Group

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("gurpalar yaratilmoqda...")
        for _ in range(100):
            teacher = Teacher.objects.all().order_by("?").first()
            Group.objects.create(
                name=fake_data.word(),
                teacher=teacher
            )
        # oq, yashil, qizil
        self.stdout.write(self.style.SUCCESS("100 ta gurpa yaratildi."))
