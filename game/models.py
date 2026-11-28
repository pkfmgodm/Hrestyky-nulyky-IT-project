from django.contrib import admin
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Game(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="games", verbose_name="Користувач"
    )
    board = models.CharField("Ігрове поле", max_length=25, default="" * 25)
    is_finished = models.BooleanField("Завершено", default=False)
    created_at = models.DateTimeField("Дата створення", auto_now_add=True)

    class Meta:
        verbose_name = "Гра"
        verbose_name_plural = "Ігри"

    def __str__(self):
        return f"Game #{self.pk} for {self.user.username}"

    @property
    @admin.display(description="Кількість ходів")
    def moves_count(self):
        return self.moves.count()


class Move(models.Model):
    game = models.ForeignKey(
        Game, on_delete=models.CASCADE, related_name="moves", verbose_name="Гра"
    )
    symbol = models.CharField("Символ", max_length=1)
    cell = models.PositiveIntegerField(
        "Клітинка", validators=[MinValueValidator(1), MaxValueValidator(25)]
    )
    created_at = models.DateTimeField("Дата ходу", auto_now_add=True)

    class Meta:
        verbose_name = "Хід"
        verbose_name_plural = "Ходи"

    def __str__(self):
        return f"Move {self.symbol} {self.cell}"
