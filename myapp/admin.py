from django.contrib import admin
from myapp.models import IDCard, Subject, ClassRoom, Student

@admin.register(IDCard)
class IDCardAdmin(admin.ModelAdmin):
    list_display = ["id", "card_number"]
    search_fields = ["card_number"]

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]

@admin.register(ClassRoom)
class ClassRoomAdmin(admin.ModelAdmin):
    list_display = ["id", "name"]
    search_fields = ["name"]

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "id_card", "classroom", "get_subjects"]
    search_fields = ["name", "id_card__card_number"]
    list_filter = ["classroom", "subjects"]
    list_display_links = ["name"]
    filter_horizontal = ["subjects"]
    
    def get_subjects(self, obj):
        return ", ".join([s.name for s in obj.subjects.all()])
    get_subjects.short_description = "Subjects"