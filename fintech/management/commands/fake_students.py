from django.core.management.base import BaseCommand
from faker import Faker
from fintech.models import Student, Group

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("Studentlar yaratilmoqda...")
        for _ in range(100):
            group = Group.objects.all().order_by("?").first()
            Student.objects.create(
                first_name=fake_data.first_name(),
                last_name=fake_data.last_name(),
                group=group
            )
        # oq, yashil, qizil
        self.stdout.write(self.style.SUCCESS("100 ta student yaratildi."))
