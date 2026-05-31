from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Book, Reader

# Проверка: входит ли пользователь в группу "Readers"
def is_not_reader_group(user):
    return not user.groups.filter(name='Readers').exists()

@login_required
def book_list(request):
    mode = request.GET.get('mode', 'all')
    
    if mode == 'available':
        books = Book.objects.filter(is_available=True)
    else:
        books = Book.objects.all()
        
    return render(request, 'library/book_list.html', {'books': books, 'mode': mode})

# Просмотр читателей и их книг (запрещено для группы Readers)
@login_required
@user_passes_test(is_not_reader_group, login_url='book_list', redirect_field_name=None)
def reader_list(request):
    readers = Reader.objects.all()
    return render(request, 'library/reader_list.html', {'readers': readers})