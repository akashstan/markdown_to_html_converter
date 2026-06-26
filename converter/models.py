"""
Database model for the converter app.
ConversionHistory stores every markdown -> html conversion.
"""

from django.db import models


class ConversionHistory(models.Model):
    # Auto-incrementing ID (Django creates this automatically as 'id',
    # but we declare it explicitly here for clarity)
    id = models.AutoField(primary_key=True)

    # The original markdown text submitted by the user
    markdown_text = models.TextField()

    # The generated HTML output
    html_output = models.TextField()

    # Timestamp set automatically when the record is created
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']  # Newest conversions first

    def __str__(self):
        # Show a short preview of the markdown text in the admin panel
        preview = self.markdown_text[:50].replace('\n', ' ')
        return f"Conversion #{self.id} - {preview}..."
