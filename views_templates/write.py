import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")
from django.db import connection
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
from onlinecourse.models import Course

def add_course(name, description, pub_date,image=None):
    course = Course(name=name, description=description, pub_date=pub_date,image=image)
    course.save()

# add_course('Python Basics', 'Learn the basics of Python programming.', '2024-01-01','static\\media\\course_images\\python.png')
# add_course('Django Basics', 'Learn the basics of Django programming.', '2024-01-02','static\\media\\course_images\\django.png')

pythone=Course.objects.get(pk=1)
pythone.image='course_images\\python.png'
pythone.save()
print(pythone)
# add_course('C Basics', 'Learn the basics of C programming.', '2024-01-02')


