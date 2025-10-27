from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from blog_app.models import*

def signup_page(request):
    if request.method=='POST':
        username=request.POST.get('username')
       
        
        full_name=request.POST.get('full_name')
        email=request.POST.get('email')
        user_type=request.POST.get('user_type')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        
        username_exists=UserInfoModel.objects.filter(username=username).exists()
    
        email_exists=UserInfoModel.objects.filter(email=email).exists()
        
        if username_exists or email_exists:
            return redirect('signup_page')
        if password==confirm_password:
            UserInfoModel.objects.create_user(
                username=username,
                full_name=full_name,
                email=email,
                user_type=user_type,
                password=password,
            )
            return redirect('home_page')
    
    return render(request,'auth/signup_page.html')

def login_page(request):
    
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        user= authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            return redirect('home_page')

    return render(request,'auth/login_page.html')


def logout_page(request):
    logout(request)
    return redirect('login_page')




def home_page(request):
    return render(request,'home_page.html')





def create_post(request):
    
    if request.method=='POST':
        title=request.POST.get('title')
        category=request.POST.get('category')
        image=request.POST.get('image')
        status=request.POST.get('status')
        published_date=request.POST.get('published_date')
        
        
        PostModel.objects.create(
            title=title,
            category=category,
            image=image,
            status=status,
            published_date=published_date,
            created_by=request.user,
        
        )
        return redirect('list_post')

    

    return render(request,'post/create_post.html')


def list_post(request):
    
    post_data=PostModel.objects.all()
    
    context={
        'post_data':post_data
    }
    
    return render(request,'post/list_post.html',context)



def edit_post(request,p_id):
    postdata=PostModel.objects.get(id=p_id)
    
    
    
    context={
        'postdata',postdata
    }
    
    return render(request,'post/edit_post.html',context)


def delete_post(request,p_id):
    PostModel.objects.get(id=p_id).delete()
    
    return render(request,'post/delete_post.html')

