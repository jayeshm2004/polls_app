from django.test import TestCase
from django.utils import timezone
import datetime
from .models import Question

# Create your tests here.

class QuestionModelTestCase(TestCase):
    '''
    was published recently is returning false for question whose pub_date is in future
    '''
    def test_was_published_recently_with_last_date(self):
        time=timezone.now()+datetime.timedelta(days=30)
        future_question=Question(pub_date=time)
        self.assertIs(future_question.was_published_recently(),False)

