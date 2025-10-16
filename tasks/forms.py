from django import forms

class TaskForm(forms.Form):
    title = forms.CharField(label="Задача", max_length=200)
    due_date = forms.DateField(label="Термін", required=False, widget=forms.DateInput(attrs={"type": "date"}))
    is_done = forms.BooleanField(label="Готово", required=False)
