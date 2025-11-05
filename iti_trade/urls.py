from django.urls import path
from . import views

urlpatterns = [
    # Trade endpoints
    path('trades/', views.get_all_trades, name='get_all_trades'),
    path('trades/<str:trade_id>/', views.get_trade_by_id, name='get_trade_by_id'),
    path('trades/category/<str:category>/', views.get_trades_by_category, name='get_trades_by_category'),
    
    # Skill endpoints
    path('skills/', views.get_all_skills, name='get_all_skills'),
    path('skills/trade/<str:trade_id>/', views.get_skills_by_trade, name='get_skills_by_trade'),
    
    # Job opportunity endpoints
    path('jobs/search/', views.search_jobs, name='search_jobs'),  
    path('jobs/', views.get_all_job_opportunities, name='get_all_job_opportunities'),
    path('jobs/trade/<str:trade_id>/', views.get_jobs_by_trade, name='get_jobs_by_trade'),
    path('jobs/<str:job_id>/', views.get_job_by_id, name='get_job_by_id'),
    
]