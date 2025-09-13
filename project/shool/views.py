from django.shortcuts import render, HttpResponse
from .models import Student, Course, Enrollment
from datetime import date

def index(request):
    # course = Course.objects.create(title = "Python", department =1, credits =0)
    # course = Course.objects.create(title = "JavaScripts", department =2, credits =3)
    # course = Course.objects.create(title = "C#", department =3, credits =5)
    # course = Course.objects.create(title = "C++", department =4, credits =0)
    # course = Course.objects.create(title = "Повар-Кондитер", department =5, credits =8)
    # course = Course.objects.create(title = "Бизнес", department =6, credits =7)




    # student = Student.objects.create(name = "Виктория", student_id =1, email = "vika@gmail.com" )
    # student = Student.objects.create(name = "Олег", student_id = 2, email = "oleg@gmail.com")
    # student = Student.objects.create(name = "Татьяна", student_id = 3, email = "tatyana@gmail.com")
    # student = Student.objects.create(name = "Роберт", student_id = 4, email = "robert@gmail.com")
    # student = Student.objects.create(name = "Валентина", student_id = 5, email = "valya@gmail.com")
    # student = Student.objects.create(name = "Николай", student_id = 6, email = "kolya@gmail.com")
    # student = Student.objects.create(name = "Элеонора", student_id = 7, email = "alya@gmail.com")
    # student = Student.objects.create(name = "Илья", student_id = 8, email = "ilya@gmail.com")
    # student = Student.objects.create(name = "Марта", student_id = 9, email = "marta@gmail.com")
    # student = Student.objects.create(name = "Артем", student_id = 10, email = "artem@gmail.com")
    # student = Student.objects.create(name = "Дарья", student_id = 11, email = "darya@gmail.com")
    # student = Student.objects.create(name = "Ваз", student_id = 12, email = "vaz@gmail.com")





    # student1 = Student.objects.get(name="Виктория")
    # course1 = Course.objects.get(title="Python")
    # shool_student_create1 = Enrollment.objects.create(student = student1, course =course1 ,enrollment_date=date(2024, 9, 1),grade=8, semester=1)


    # student2 = Student.objects.get(name="Олег")
    # course2 = Course.objects.get(title="JavaScripts")
    # shool_student_create2= Enrollment.objects.create(student = student2, course = course2,enrollment_date=date(2024, 9, 1),grade=12, semester=2 )


    # student3 = Student.objects.get(name="Татьяна")
    # course3 = Course.objects.get(title="C#")
    # shool_student_create3 = Enrollment.objects.create(student = student3, course = course3,enrollment_date=date(2024, 9, 1),grade=5, semester=3)



    # shool_student_create4 = Enrollment.objects.create(student = student1, course = course2,enrollment_date=date(2024, 9, 2),grade=12, semester=2)
    
    





    # student5 = Student.objects.get(name = "Олег")
    # course5 = Course.objects.get(title = "Повар-Кондитер")
    # shool_student_create4 = Enrollment.objects.create(
    #     student = student5,
    #     course = course5,
    #     enrollment_date=date(2024, 9, 1),
    #     grade=78,
    #     semester=2)


    # student6 = Student.objects.get(name = "Николай")
    # course6 = Course.objects.get(title = "Повар-Кондитер")
    # shool_student_create4 = Enrollment.objects.create(student = student6, course = course6,enrollment_date=date(2024, 9, 2),grade=90, semester=2)

    # student7 = Student.objects.get(name = "Марта")
    # course7 = Course.objects.get(title = "Повар-Кондитер")
    # shool_student_create4 = Enrollment.objects.create(
    #     student = student7, 
    #     course = course7,
    #     enrollment_date=date(2024, 9, 2),
    #     grade=60, 
    #     semester=2)

    # student8 = Student.objects.get(name = "Валентина")
    # course8 = Course.objects.get(title = "Повар-Кондитер")
    # shool_student_create4 = Enrollment.objects.create(
    #     student = student8, 
    #     course = course8,
    #     enrollment_date=date(2024, 9, 2),
    #     grade=85,
    #     semester=2)

    




    


    return HttpResponse("Успешно")
