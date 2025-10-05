from django.shortcuts import render
from django.db.models import Q
from .models import Book, Category

# واجهة عرض جميع الكتب
# تعرض قائمة بجميع الكتب في المكتبة
# URL: /books/
def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books, 'library_name': 'مكتبة زكرياء'})

# واجهة عرض جميع الأقسام
# تعرض قائمة بجميع الأقسام
# URL: /categories/
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'library/category_list.html', {'categories': categories, 'library_name': 'مكتبة زكرياء'})

# واجهة البحث عن الكتب
# تبحث في العنوان أو المؤلف
# URL: /search/?q=كلمة_بحث
def search(request):
    query = request.GET.get('q')
    results = Book.objects.filter(Q(title__icontains=query) | Q(author__icontains=query)) if query else []
    return render(request, 'library/search_results.html', {'results': results, 'query': query, 'library_name': 'مكتبة زكرياء'})

# واجهة تفاصيل الكتاب
# تعرض تفاصيل كتاب محدد
# URL: /books/<int:id>/
def book_detail(request, id):
    book = Book.objects.get(id=id)
    return render(request, 'library/book_detail.html', {'book': book, 'library_name': 'مكتبة زكرياء'})
