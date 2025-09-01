from django.contrib import admin
from .models import Question,Choice
# Register your models here.
'''
creating a class so that we can generate choices as we add a new question itself without working
in different models
'''
class ChoiceInline(admin.TabularInline):
  model=Choice
  initial_num=3
  def get_extra(self, request, obj = None, **kwargs):
    if obj is not None:
      return self.initial_num-obj.choice_set.count()
    return self.initial_num

class QuestionAdmin(admin.ModelAdmin):
  # fields=["pub_date","question_text"]
  '''
  Passing the field values using fields variable to the QuestionAdmin ,These fields are used in the 
  admin page of django website
  '''
  
  fieldsets=[
    (None,{"fields":["question_text"]}),
    ("Date information",{"fields":["pub_date"],"classes":["collapse"]}),
  ]
  inlines=[ChoiceInline]
  search_fields=['question_text']
  
  list_display=['question_text','pub_date','was_published_recently']

admin.site.register(Question,QuestionAdmin)
