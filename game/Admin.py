from django.contrib import admin
from django.contrib.auth.models import Group
from .models import Game, Move


class MoveInline(admin.TabularInline):
  model = Move
  extra = 0


class GameAdmin(admin.ModelAdmin):
  list_display = ("user", "board", "moves_count", "is_finished", "created_at")
  list_filter = ("user", "is_finished")
  search_fields = ("user__username", "board")
  inlines = [MoveInline]
  date_hierarchy = "created_at"
  
  def get_queryset(self, request):
    queryset = super().get_queryset(request)
    return queryset.prefetch_related("moves")

admin.site.register(Game, GameAdmin)
admin.site.unregister(Group)
