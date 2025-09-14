# from django.db import models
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
#         slug = slugify(unidecode(instance.name))[:50]

#     Klass = instance.__class__
#     qs_exists = Klass.objects.filter(slug=slug).exists()
#     if qs_exists:
#         new_slug = slugify(unidecode(instance.title))[:46] + get_random_string(4)
#         return unique_slug_generator(instance, new_slug=new_slug)
#     return slug
# # Create your models here.
# class Category(models.Model):
#     name = models.CharField(max_length=100)
#     slug = models.SlugField(blank=True)
    
#     def save(self, *args, **kwargs):
#         if not self.slug:
#             self.slug = unique_slug_generator(self)
#         super(Category, self).save(*args, **kwargs)
    

#     def __str__(self):
#         return self.name

from django.db import models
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
        # Transliterate the name to Latin script
        transliterated_name = translator.translate(instance.name, src='hi', dest='en').text
        slug = slugify(unidecode(transliterated_name))[:50]

    Klass = instance.__class__
    qs_exists = Klass.objects.filter(slug=slug).exists()
    if qs_exists:
        new_slug = slug[:46] + get_random_string(4)
        return unique_slug_generator(instance, new_slug=new_slug)
    return slug

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(blank=True)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug_generator(self)
        super(Category, self).save(*args, **kwargs)
    
    def __str__(self):
        return self.name
