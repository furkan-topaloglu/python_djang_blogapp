from django.http.response import HttpResponse
from django.shortcuts import render
data={
    "blogs": [
        {
            "id": 1,
            "title": "Sıfırdan Programlama Kursu",
            "image": "blog/img/indir.jpg",
            "is_active": True,
            "is_home": True,
            "description": "Kursun amacı programlama alanında uzmanlaşmak ve kariyer yolunda ilerlemek için gerekli olan bilgileri edinmektir.",
        }
        ,{
            "id": 2,
            "title": "Sıfırdan Web Programlama Kursu",
            "image": "blog/img/web-programlama.jpg",
            "is_active": True,
            "is_home": True,
            "description": "Kursun amacı programlama alanında uzmanlaşmak ve kariyer yolunda ilerlemek için gerekli olan bilgileri edinmektir.",
        }
        ,{
            "id": 3,
            "title": "Sıfırdan Mobil Uygulama Geliştirme Kursu",
            "image": "blog/img/mobil-programlama.jpg",
            "is_active": True,
            "is_home": True,
            "description": "Kursun amacı programlama alanında uzmanlaşmak ve kariyer yolunda ilerlemek için gerekli olan bilgileri edinmektir.",
        }
        ,{
            "id": 4,
            "title": "Sıfırdan Etik Hackleme Kursu",
            "image": "blog/img/hacker.jpeg",
            "is_active": True,
            "is_home": True,
            "description": "Kursun amacı programlama alanında uzmanlaşmak ve kariyer yolunda ilerlemek için gerekli olan bilgileri edinmektir.",
        }
        ,{
            "id": 5,
            "title": "Sıfırdan Ofiste Verimlilik Kursu",
            "image": "blog/img/ofis.jpg",
            "is_active": True,
            "is_home": True,
            "description": "Kursun amacı programlama alanında uzmanlaşmak ve kariyer yolunda ilerlemek için gerekli olan bilgileri edinmektir.",
        }
     ]
}
# Create your views here.


def home(request):
    blogs_data = [blog for blog in data["blogs"] if blog.get("is_home")]
    context={
        "blogs": blogs_data
    }
    return render(request,"blog/index.html", context)

def blogs(request):
    blogs_data = [blog for blog in data["blogs"] if blog.get("is_active")]
    context={
        "blogs": blogs_data
    }
    return render(request,"blog/blogs.html", context)

def blog_detail(request, id):
    selected_blog = None
    for blog in data["blogs"]:
        if blog["id"] == id:
            selected_blog = blog
            break
    
    context = {
        "blog": selected_blog
    }
    return render(request, "blog/blog-details.html", context)