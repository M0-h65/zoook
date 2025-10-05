from django.urls import path
from .views import book_list, category_list, search, book_detail

urlpatterns = [
    path('books/', book_list, name='book_list'),
    path('categories/', category_list, name='category_list'),
    path('search/', search, name='search'),
    path('books/<int:id>/', book_detail, name='book_detail'),
]
# شرح: هذا الملف يربط كل واجهة بعنوان URL خاص بها.