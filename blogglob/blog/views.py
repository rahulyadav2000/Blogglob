from django.shortcuts import render, get_object_or_404, redirect
from .models import Blog
from .forms import BlogForm

# Create your views here.


def home(request):
    return render(request, "blog/home.html")


def blog_list(request):
    blogs = Blog.objects.all().order_by(
        "-created_at"
    )  # return all blogs ordered by created_at
    return render(request, "blog/blog_list.html", {"blogs": blogs})


def blog_create(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(
                commit=False
            )  # returns object which is not saved to the database yet
            blog.user = request.user  # set user to blog
            blog.save()  # save blog to database
            return redirect("blog_list")  # redirect to list; always in string format
        pass
    else:
        form = BlogForm()  # create form
    return render(request, "blog/blog_create.html", {"form": form})


def blod_edit(request, blog_id):
    blog = get_object_or_404(Blog, pk=blog_id, user=request.user)  # get blog object
    if request.method == "POST":
        form = BlogForm(
            request.POST, request.FILES, instance=blog
        )  # instance is the object (blog) which is already saved to the database and we want to edit
        if form.is_valid():
            blog = form.save(commit=False)
            blog.user = request.user
            blog.save()
            return redirect("blog_list")
    else:
        form = BlogForm(instance=blog)
    return render(request, "blog/blog_create.html", {"form": form})


def blog_delete(request, blog_id):
    blog = get_object_or_404(Blog, pk=blog_id, user=request.user)
    if request.method == "POST":
        blog.delete()
        return redirect("blog_list")
    return render(request, "blog/blog_delete.html", {"blog": blog})
