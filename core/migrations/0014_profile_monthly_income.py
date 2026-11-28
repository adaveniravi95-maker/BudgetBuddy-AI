from decimal import Decimal
import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0013_restore_imported_transaction_identity'),
    ]

    operations = [
        migrations.AddField(
            model_name='profile',
            name='monthly_income',
            field=models.DecimalField(
                decimal_places=2,
                default=Decimal('0.00'),
                max_digits=10,
                validators=[django.core.validators.MinValueValidator(Decimal('0.00'))],
            ),
        ),
        migrations.AlterField(
            model_name='profile',
            name='role',
            field=models.CharField(
                choices=[
                    ('student', 'Student'),
                    ('premium', 'Premium User'),
                    ('admin', 'Admin'),
                ],
                default='student',
                max_length=20,
            ),
        ),
    ]
