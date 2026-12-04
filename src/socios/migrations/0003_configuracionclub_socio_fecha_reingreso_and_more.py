import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


def crear_configuracion_inicial(apps, schema_editor):
    # Parte con los mismos valores que antes estaban en settings.py
    ConfiguracionClub = apps.get_model('socios', 'ConfiguracionClub')
    ConfiguracionClub.objects.get_or_create(pk=1, defaults={'monto_cuota': 5000, 'dia_vencimiento': 3})


class Migration(migrations.Migration):

    dependencies = [
        ('socios', '0002_pago_forma_pago_socio_activo'),
    ]

    operations = [
        migrations.CreateModel(
            name='ConfiguracionClub',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('monto_cuota', models.DecimalField(decimal_places=2, default=5000, help_text='Valor de la cuota mensual en pesos. Se sugiere al registrar cada pago.', max_digits=10, validators=[django.core.validators.MinValueValidator(0)])),
                ('dia_vencimiento', models.PositiveSmallIntegerField(default=3, help_text='Día del mes en que vence la cuota (entre 1 y 28).', validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(28)])),
            ],
            options={
                'verbose_name': 'configuración de la cuota',
                'verbose_name_plural': 'configuración de la cuota',
            },
        ),
        migrations.AddField(
            model_name='socio',
            name='fecha_reingreso',
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AlterField(
            model_name='pago',
            name='socio',
            field=models.ForeignKey(on_delete=django.db.models.deletion.RESTRICT, related_name='pagos', to='socios.socio'),
        ),
        migrations.RunPython(crear_configuracion_inicial, migrations.RunPython.noop),
    ]
