from django.urls import path
from . import views

app_name = 'core_api'

urlpatterns = [
    # Migration and production setup endpoints
    path('migrate/', views.run_migrations, name='migrate'),
    path('migrate-robotic-buddy/', views.migrate_robotic_buddy, name='migrate_robotic_buddy'),
    path('check-robotic-buddy/', views.check_robotic_buddy, name='check_robotic_buddy'),
    path('populate-cyber-challenges/', views.populate_cyber_challenges, name='populate_cyber_challenges'),
    path('populate-cyberbully-challenges/', views.populate_cyberbully_challenges_web, name='populate_cyberbully_challenges'),
    path('run-production-migrations/', views.run_production_migrations, name='run_production_migrations'),
    path('fix-migration-conflicts/', views.fix_migration_conflicts, name='fix_migration_conflicts'),
    path('create-sample-courses/', views.create_sample_courses, name='create_sample_courses'),
    path('create-production-superuser/', views.create_production_superuser, name='create_production_superuser'),
    
    # Analytics and tracking endpoints
    path('track-event/', views.track_event_fallback, name='track_event_fallback'),
    path('analytics/track/', views.analytics_track_api, name='analytics_track_api'),
    path('mixpanel-test/', views.mixpanel_test, name='mixpanel_test'),
    
    # Game review endpoint
    path('submit-game-review/', views.submit_game_review, name='submit_game_review'),
    
    # Health check
    path('health/', views.health_check, name='health_check'),
    
    # Test endpoint
    path('test-home/', views.simple_home_test, name='test_home'),
]