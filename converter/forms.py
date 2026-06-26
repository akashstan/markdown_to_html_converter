"""
Django Forms for handling markdown text input and file uploads.
"""

from django import forms


class MarkdownForm(forms.Form):
    """Form for typing markdown text directly into the textarea."""
    markdown_text = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'id': 'markdown-input',
            'rows': 15,
            'placeholder': 'Type your markdown here...'
        }),
        required=False  # We validate manually in the view (file upload OR text)
    )


class MarkdownFileForm(forms.Form):
    """Form for uploading a .md file."""
    markdown_file = forms.FileField(
        required=False,
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )

    def clean_markdown_file(self):
        """Validate that the uploaded file has a .md or .txt extension."""
        file = self.cleaned_data.get('markdown_file')
        if file:
            if not file.name.lower().endswith(('.md', '.txt', '.markdown')):
                raise forms.ValidationError(
                    "Invalid file type. Please upload a .md or .txt file."
                )
        return file
