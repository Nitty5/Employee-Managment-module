from django.contrib import admin
from .models import DynamicForm, FormField

@admin.register(DynamicForm)
class DynamicFormAdmin(admin.ModelAdmin):
    list_display = ('id','name', 'created_by')
    search_fields = ('name',)
    list_filter = ('created_by',)


@admin.register(FormField)
class FormFieldAdmin(admin.ModelAdmin):
    list_display = ('id','label', 'field_type', 'order')
    search_fields = ('label',)
    list_filter = ('field_type',)
