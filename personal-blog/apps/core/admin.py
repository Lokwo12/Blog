from django.contrib import admin
from .models import UserProfile, SiteSettings

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio', 'location', 'birth_date')
    search_fields = ('user__username', 'bio', 'location')

class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'site_description', 'contact_email')
    search_fields = ('site_name',)

admin.site.register(UserProfile, UserProfileAdmin)
admin.site.register(SiteSettings, SiteSettingsAdmin)