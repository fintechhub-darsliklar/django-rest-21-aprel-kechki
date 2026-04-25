from django.core.management.base import BaseCommand
from faker import Faker
from random import randint
from aprel23.models import Lcenter

fake_data = Faker("uz_Uz")

class Command(BaseCommand):

    def handle(self, *args, **options):
        print("Lcenterlar yaratilmoqda...")
        for _ in range(100):
            Lcenter.objects.create(
                name=fake_data.word(),
                address= fake_data.address(),
                students_count=randint(10000, 99999),
                is_active=True if randint(0,1) else False
            )
        self.stdout.write(self.style.SUCCESS("100 ta Lcenterlar yaratildi."))