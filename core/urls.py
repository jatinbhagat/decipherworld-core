from django.urls import path
from . import views

app_name = 'core'

# REMOVED: All static marketing pages (now handled by Hugo Static Web App)
# - HomeView (homepage)
# - about, courses, teachers, students, schools, gallery, contact
# - These are now served by Hugo for better performance and SEO

urlpatterns = [
    # NO STATIC PAGES - All handled by Hugo Static Web App
    # All URLs moved to core/api_urls.py and accessed via /api/ prefix
]