from rest_framework import serializers
from .models import DynamicForm, FormField


class FormFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = FormField
        fields = ['id', 'name', 'type', 'required']

class DynamicFormSerializer(serializers.ModelSerializer):
    fields = FormFieldSerializer(many=True)

    class Meta:
        model = DynamicForm
        fields = ['id', 'name', 'fields']

    def create(self, validated_data):
        fields_data = validated_data.pop('fields')
        form = DynamicForm.objects.create(**validated_data)

        for field in fields_data:
            FormField.objects.create(form=form, **field)

        return form

    def update(self, instance, validated_data):
        fields_data = validated_data.pop('fields')
        instance.name = validated_data.get('name', instance.name)
        instance.save()

        instance.fields.all().delete()

        for field in fields_data:
            FormField.objects.create(form=instance, **field)

        return instance