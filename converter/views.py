"""
Views for the converter app.
Handles: home page (convert markdown), history page, delete actions.
"""

import markdown
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views import View
from django.db.models import Q

from .models import ConversionHistory
from .forms import MarkdownForm, MarkdownFileForm


class HomeView(View):
    """
    Handles GET (show empty form) and POST (convert markdown to HTML)
    requests on the home page.
    """
    template_name = 'home.html'

    def get(self, request):
        """Show the empty markdown input form."""
        form = MarkdownForm()
        file_form = MarkdownFileForm()
        return render(request, self.template_name, {
            'form': form,
            'file_form': file_form,
        })

    def post(self, request):
        """
        Convert submitted markdown (typed text OR uploaded file) to HTML,
        save it to the database, and show the result.
        """
        form = MarkdownForm(request.POST)
        file_form = MarkdownFileForm(request.POST, request.FILES)

        markdown_text = ''

        # Check if a file was uploaded
        uploaded_file = request.FILES.get('markdown_file')

        if uploaded_file:
            # Validate the file extension using the form
            if not file_form.is_valid():
                messages.error(request, file_form.errors['markdown_file'][0])
                return render(request, self.template_name, {
                    'form': form, 'file_form': file_form,
                })
            try:
                # Read the uploaded file content as text
                markdown_text = uploaded_file.read().decode('utf-8')
            except UnicodeDecodeError:
                messages.error(request, "Could not read the file. Please upload a valid text/markdown file.")
                return render(request, self.template_name, {
                    'form': form, 'file_form': file_form,
                })
        else:
            # Otherwise use the text typed into the textarea
            markdown_text = request.POST.get('markdown_text', '').strip()

        # --- Validation: empty input ---
        if not markdown_text or not markdown_text.strip():
            messages.error(request, "Markdown input cannot be empty. Please type some text or upload a file.")
            return render(request, self.template_name, {
                'form': form, 'file_form': file_form,
            })

        # --- Convert markdown to HTML ---
        # extensions used:
        #   'extra'      -> tables, fenced code, footnotes, etc.
        #   'codehilite' -> syntax highlighting for code blocks
        #   'nl2br'      -> converts single newlines to <br>
        html_output = markdown.markdown(
            markdown_text,
            extensions=['extra', 'codehilite', 'nl2br']
        )

        # --- Save to database ---
        ConversionHistory.objects.create(
            markdown_text=markdown_text,
            html_output=html_output
        )

        messages.success(request, "Markdown converted successfully!")

        return render(request, self.template_name, {
            'form': MarkdownForm(initial={'markdown_text': markdown_text}),
            'file_form': MarkdownFileForm(),
            'markdown_text': markdown_text,
            'html_output': html_output,
            'converted': True,
        })


class HistoryView(View):
    """Displays all past conversions, with search support."""
    template_name = 'history.html'

    def get(self, request):
        query = request.GET.get('q', '').strip()
        history = ConversionHistory.objects.all()

        if query:
            # Search inside markdown text or html output
            history = history.filter(
                Q(markdown_text__icontains=query) | Q(html_output__icontains=query)
            )

        return render(request, self.template_name, {
            'history': history,
            'query': query,
        })


def delete_conversion(request, pk):
    """Delete a single conversion record by its ID."""
    record = get_object_or_404(ConversionHistory, pk=pk)
    record.delete()
    messages.success(request, f"Conversion #{pk} deleted successfully.")
    return redirect('history')


def delete_all_conversions(request):
    """Delete ALL conversion history records."""
    if request.method == 'POST':
        count = ConversionHistory.objects.count()
        ConversionHistory.objects.all().delete()
        messages.success(request, f"All {count} conversions deleted successfully.")
    return redirect('history')
