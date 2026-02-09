from django.contrib import admin
from myapp.models import IDCard, Subject, ClassRoom, Student


@admin.register(IDCard)
class IDCardAdmin(admin.ModelAdmin):
    list_display = ("id", "card_number")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    list_display = ("id", "name")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "id_card", "classroom")
    filter_horizontal = ("subjects",)
