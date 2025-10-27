
from django.urls import path
from blog_app.views import*

urlpatterns = [
    path('',home_page,name='home_page'),
    path('signup_page/',signup_page,name='signup_page'),
    path('login_page/',login_page,name='login_page'),
    path('logout_page/',logout_page,name='logout_page'),
    
    
    #...........post...........
    
    path('create_post/',create_post,name='create_post'),
    path('list_post/',list_post,name='list_post'),
    path('list_post/<int:p_id>/',list_post,name='list_post'),
    path('delete_post/<int:p_id>/',delete_post,name='delete_post'),
    
    
    
]