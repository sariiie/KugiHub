from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    # worker
    path('', views.home_view, name='home'),
    path('jobs/', views.find_work_view, name='find_work'),
    path('jobs/<int:job_id>/', views.job_detail_view, name='job_detail'),
    path('jobs/<int:job_id>/apply/', views.apply_view, name='apply'),
    path('my-applications/', views.my_applications_view, name='applications'),
    path('applications/<int:application_id>/cancel/', views.cancel_application_view, name='cancel_application'),
    path('portfolio/add/', views.add_portfolio_view, name='add_portfolio'),
    path('portfolio/<int:item_id>/delete/', views.delete_portfolio_view, name='delete_portfolio'),

    # employer
    path('employer/', views.employer_home_view, name='employer'),
    path('employer/post/', views.post_job_view, name='post_job'),
    path('employer/jobs/', views.my_jobs_view, name='my_jobs'),
    path('employer/jobs/<int:job_id>/applicants/', views.job_applicants_view, name='job_applicants'),
    path('employer/jobs/<int:job_id>/edit/', views.edit_job_view, name='edit_job'),
    path('employer/jobs/<int:job_id>/delete/', views.delete_job_view, name='delete_job'),
    path('employer/jobs/<int:job_id>/status/', views.job_status_view, name='job_status'),
    path('employer/applications/<int:application_id>/decide/', views.application_decision_view, name='decide_application'),
    path('workers/<int:worker_id>/', views.worker_detail_view, name='worker_detail'),

    # both roles
    path('profile/photo/', views.upload_photo_view, name='upload_photo'),
    path('avatar/<int:user_id>/', views.avatar_view, name='avatar'),
    path('messages/', views.inbox_view, name='inbox'),
    path('messages/<int:application_id>/', views.chat_view, name='chat'),
    path('messages/<int:application_id>/poll/', views.chat_poll_view, name='chat_poll'),
    path('profile/', views.profile_view, name='profile'),
    path('trust-score/', views.trust_score_view, name='trust'),
    path('jobs/<int:job_id>/review/', views.review_view, name='review'),

    # administrator
    path('admin-console/', views.admin_home_view, name='admin_home'),
    path('admin-console/listings/', views.admin_listings_view, name='admin_listings'),
    path('admin-console/engagement/', views.admin_engagement_view, name='admin_engagement'),
]
