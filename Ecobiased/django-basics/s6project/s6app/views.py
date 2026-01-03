from django.shortcuts import render
from django.views import View
from .models import Author, Book, Employee, Manager, SaraswatiVidyaMandir, Man
from django.http import HttpResponse
from django.db.models import Q

# Create your views here.


class BookView(View):

    def get(self, request):
        authors = Author.objects.all()
        books = Book.objects.all()
        print("authors", authors)
        print("books", books)
        author1 = Author.objects.filter(id=1)
        print("author1", author1)
        book = Book.objects.select_related('author').get(id=1)
        author = book.author
        print("book", book)
        print("author", author)
        books = Book.objects.filter(id=1).values("author")
        print("books", books)
        books = Book.objects.filter(id=1).values_list("author")
        print("books", books)

        return HttpResponse("I am from get method of BookView class")


class ManagerView(View):

    def get(self, request):
        employees = Employee.objects.all()
        managers = Manager.objects.all()
        print("employees", employees)
        print("managers", managers)
        manager = Manager.objects.filter(Q(name__icontains='man') and Q(employee__name__startswith='emp'))
        print("manager", manager)
        managers = Manager.objects.prefetch_related('employee')
        print("managers", managers)
        for manager in managers:
            print(manager.employee.all())
        return render(request, 'manager.html', context={'managers': managers})


class SaraswatiVidyaMandirView(View):

    def get(self, request):
        saraswati_vidya_mandir = SaraswatiVidyaMandir.objects.select_related('school').get(id=1)
        print("saraswati_vidya_mandir", saraswati_vidya_mandir)
        mans = Man.objects.prefetch_related('persons')
        for man in mans:
            print(man.persons.all())
        mans = Man.objects.filter(Q(name__icontains="m") & Q(name__startswith="ma"))
        return render(request, 'saraswati_vidya_mandir.html', context={'mans': mans})
