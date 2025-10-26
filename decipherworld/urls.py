from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect
from django.views.generic import RedirectView
from core.views_robots import robots_txt
from core.sitemap_views import simple_sitemap

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', simple_sitemap, name='sitemap'),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('favicon.ico', RedirectView.as_view(url=settings.STATIC_URL + 'favicon.ico', permanent=True)),
    
    # ONLY DYNAMIC GAME FUNCTIONALITY - Static content handled by Hugo
    path('game/buddy/', include('robotic_buddy.urls')),  # Actual game play
    path('game/learn/', include('group_learning.urls')),  # Actual game play
    path('game/cyber/', include('cyber_city.urls')),      # Actual game play
    
    # CRITICAL: Keep for backwards compatibility and some API endpoints
    path('buddy/', include('robotic_buddy.urls')),  # Backwards compatibility
    path('learn/', include('group_learning.urls')),  # Backwards compatibility
    path('cyber-city/', include('cyber_city.urls')), # Backwards compatibility
    
    # API endpoints for analytics and utilities
    path('api/', include('core.api_urls')),  # API-only URLs
    
    # FUTURE AUTH ENDPOINTS (to be implemented)
    # path('login/', auth_views.login_view, name='login'),
    # path('signup/', auth_views.signup_view, name='signup'),
]

# Serve static files during development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)