from django.urls import path
from . import views

# http://127.0.0.1:8000    -> Ana Sayfa
# http://127.0.0.1:8000/index -> Ana Sayfa
# http://127.0.0.1:8000/blogs -> Bloglar Sayfası     
# http://127.0.0.1:8000/blogs/5 -> Blog Detay Sayfası     

#Http'lere göre yönlendirme yapacağız. Bunların fonksiyonları views.py dosyasında yaptık.


urlpatterns = [
    path('', views.home, name='home'),
    path('index/', views.home),
    path('blogs/', views.blogs, name='blogs'),
    path('blogs/<int:id>/', views.blog_detail, name='blog_details'),
]
