from django.core.management.base import BaseCommand
from faker import Faker
from random import randint
from aprel23.models import Cateogry

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("Categorylar yaratilmoqda...")
        for _ in range(100):
            Cateogry.objects.create(
                title=fake_data.word(),
                is_active=True if randint(0,1) else False
            )
        self.stdout.write(self.style.SUCCESS("100 ta category yaratildi."))