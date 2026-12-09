from django.core.management.base import BaseCommand
from django.db import connections
import time

# error raised by psycopg2 when the database is not available
# (adaptor layer need to catch the error before it reaches Django)
from psycopg2 import OperationalError as Psycopg2Error

# error raised by Django when the database is not available
from django.db.utils import OperationalError


class Command(BaseCommand):

    def handle(self, *args, **options):

        self.stdout.write('Waiting for database...')
        db_up = False
        while not db_up:
            try:
                self.check(databases=['default'])
                connections['default'].ensure_connection()
                db_up = True
            except (Psycopg2Error, OperationalError):
                self.stdout.write('Database unavailable, waiting 1 second...')
                time.sleep(1)
        self.stdout.write(self.style.SUCCESS('Database available!'))
