from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import BlogPost
from .serializers import BlogPostSerializer


@api_view(["GET","POST"])
def blog_posts(request):
    if request.method=="GET":
        posts = BlogPost.objects.all().order_by("-created_at")
        serializer = BlogPostSerializer(posts,many=True)
        return Response(serializer)
    
    if request.method == "POST":
        serializer = BlogPostSerializer(posts,many=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
    return Response(serializer.errors,status=400)

@api_view(["POST"])
def like_post(request,pk):
    try:
        post = BlogPost.objects.get(id = pk)
    except BlogPost.DoesNotExist:
        return Response({"error": "Post not found"}, status=404)
    
    post.likes += 1
    post.save()
    return Response({"likes": post.likes})

@api_view(["POST"])
def dislike_post(request,pk):
    try:
        post = BlogPost.objects.get(id=pk)
    except BlogPost.DoesNotExist:
        return Response({"error":"Post not found"},status=404)
    
    post.dislike +=1
    post.save()
    return Response({"dislikes":post.dislikes})
        
    



# Create your views here.