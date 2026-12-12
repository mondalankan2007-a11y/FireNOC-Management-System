"""
URL configuration for FireNOC-Management-System project.
"""

from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import home
from applicants.views import (
    register, login_view, logout_view, my_applications, application_details,
    document_upload, my_documents, inspection_details, application_timeline,
    my_deficiencies, my_nocs, profile
)

urlpatterns = [
    # Admin Interface
    path('admin/', admin.site.urls),

    # Home Landing Page
    path('', home, name='home'),

    # Applicant Authentication Routes
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    # Applicant Module Routes
    path('applicant/', include('applicants.urls')),

    # Officer Module Routes
    path('officer/', include('officers.urls')),

    # Admin Module Routes (Admin + Database + NOC)
    path('admin-panel/', include('adminpanel.urls')),

    # Public certificate verification (Admin + Database + NOC module).
    # Deliberately outside /admin-panel/: this is the one part of the system
    # reachable without an account, because the people who need to check a
    # Fire NOC are holding the paper, not an account in this system.
    path('verify/', include('adminpanel.public_urls')),

    # Top-level My Applications route: /applications/
    path('applications/', my_applications, name='my_applications_root'),
    path('applications/<int:application_id>/', application_details, name='application_details_root'),
    path('applications/<int:application_id>/documents/', document_upload, name='document_upload_root'),

    # Top-level Documents Listing route: /documents/
    path('documents/', my_documents, name='my_documents_root'),

    # Top-level Inspection Details route: /applications/<id>/inspections/
    path('applications/<int:application_id>/inspections/', inspection_details, name='inspection_details_root'),

    # Top-level Timeline route: /applications/<id>/timeline/
    path('applications/<int:application_id>/timeline/', application_timeline, name='application_timeline_root'),

    # Top-level Deficiencies, NOCs, Profile routes
    path('deficiencies/', my_deficiencies, name='my_deficiencies_root'),
    path('my-nocs/', my_nocs, name='my_nocs_root'),
    path('profile/', profile, name='profile_root'),

    # Password Reset Flow
    path('password-reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
]

# Serve media files in development environment
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
