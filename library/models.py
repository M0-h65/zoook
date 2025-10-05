from django.db import models

# نموذج القسم (Category)
class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    # شرح: هذا النموذج يمثل قسمًا في المكتبة، مثل "روايات" أو "علوم".

# نموذج الكتاب (Book)
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    description = models.TextField()
    image = models.ImageField(upload_to='book_images/', blank=True, null=True)

    def __str__(self):
        return self.title

    # شرح: هذا النموذج يمثل كتابًا في المكتبة، ويرتبط بقسم واحد، ويحتوي على صورة غلاف.
