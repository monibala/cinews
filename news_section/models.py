from django.db import models
from news_categories.models import Category
from django.core.exceptions import ValidationError
from django.utils.text import slugify
from unidecode import unidecode
from googletrans import Translator
import random
import string

def get_random_string(size):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=size))

def unique_slug_generator(instance, new_slug=None):
    """
    This is for a Django project and it assumes your instance 
    has a model with a slug field and a title character (char) field.
    """
    translator = Translator()

    if new_slug is not None:
        slug = new_slug
    else:
        # Transliterate the title to Latin script
        transliterated_title = translator.translate(instance.title, src='hi', dest='en').text
        slug = slugify(unidecode(transliterated_title))[:50]

    Klass = instance.__class__
    qs_exists = Klass.objects.filter(slug=slug).exists()
    if qs_exists:
        new_slug = slug[:46] + get_random_string(4)
        return unique_slug_generator(instance, new_slug=new_slug)
    return slug

def validate_image_size(image):
    max_size_mb = 5
    if image.size > max_size_mb * 1024 * 1024:
        raise ValidationError(f"The maximum file size that can be uploaded is {max_size_mb}MB")

# Create your models here.

class News(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.TextField()
    image = models.ImageField(upload_to="news", validators=[validate_image_size])
    content = models.TextField()
    is_breaking = models.BooleanField(default=False)
    published_date = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(blank=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug_generator(self)
        super(News, self).save(*args, **kwargs)

    def __str__(self):
        return self.title



# from django.db import models
# from news_categories.models import Category  # Import the Category model from the categories app
# from django.core.exceptions import ValidationError
# from django.utils.text import slugify
# from unidecode import unidecode
# import random
# import string

# def get_random_string(size):
#     return ''.join(random.choices(string.ascii_uppercase + string.digits, k=size))

# def unique_slug_generator(instance, new_slug=None):
#     """
#     This is for a Django project and it assumes your instance 
#     has a model with a slug field and a title character (char) field.
#     """
#     if new_slug is not None:
#         slug = new_slug
#     else:
#         slug = slugify(unidecode(instance.title))[:50]

#     Klass = instance.__class__
#     qs_exists = Klass.objects.filter(slug=slug).exists()
#     if qs_exists:
#         new_slug = slugify(unidecode(instance.title))[:46] + get_random_string(4)
#         return unique_slug_generator(instance, new_slug=new_slug)
#     return slug

# def validate_image_size(image):
#     max_size_mb = 5
#     if image.size > max_size_mb * 1024 * 1024:
#         raise ValidationError(f"The maximum file size that can be uploaded is {max_size_mb}MB")
# # Create your models here.

# class News(models.Model):
#     category = models.ForeignKey(Category, on_delete=models.CASCADE)
#     title = models.TextField()
#     image = models.ImageField(upload_to="news", validators=[validate_image_size])
#     content = models.TextField()
#     is_breaking = models.BooleanField(default=False)
#     published_date = models.DateTimeField(auto_now_add=True)
#     slug = models.SlugField(blank=True)
    
#     def save(self, *args, **kwargs):
#         if not self.slug:
#             self.slug = unique_slug_generator(self)
#         super(News, self).save(*args, **kwargs)

#     def __str__(self):
#         return self.title
