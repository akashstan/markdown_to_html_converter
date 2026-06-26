"""
Register the ConversionHistory model so it can be managed
from the Django admin panel.
"""

from django.contrib import admin
from .models import ConversionHistory


@admin.register(ConversionHistory)
class ConversionHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'short_markdown', 'created_at')
    search_fields = ('markdown_text', 'html_output')
    list_filter = ('created_at',)
    ordering = ('-created_at',)

    def short_markdown(self, obj):
        """Show a shortened preview of the markdown text in the admin list."""
        return obj.markdown_text[:60] + ('...' if len(obj.markdown_text) > 60 else '')
    short_markdown.short_description = 'Markdown Preview'
