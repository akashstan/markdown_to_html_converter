/* ==========================================================
   Markdown to HTML Converter - Client Side JavaScript
   Handles: live preview, clear button, copy, download, file upload
   ========================================================== */

document.addEventListener('DOMContentLoaded', function () {

    const markdownInput = document.getElementById('markdown-input');
    const livePreview = document.getElementById('live-preview');
    const clearBtn = document.getElementById('clear-btn');
    const fileInput = document.getElementById('markdown-file');
    const copyBtn = document.getElementById('copy-html-btn');
    const downloadBtn = document.getElementById('download-html-btn');

    /* ---------------------------------------------------
       LIVE PREVIEW
       A very small markdown -> HTML renderer purely for
       instant client-side preview (the REAL conversion
       happens on the server using Python's markdown lib).
    --------------------------------------------------- */
    function renderLivePreview(text) {
        if (!text || text.trim() === '') {
            livePreview.innerHTML = '<p class="text-muted">Live preview will appear here as you type...</p>';
            return;
        }

        let html = text;

        // Escape basic HTML first to avoid injection issues
        html = html.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

        // Code blocks ```code```
        html = html.replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>');

        // Headings
        html = html.replace(/^###### (.*$)/gim, '<h6>$1</h6>');
        html = html.replace(/^##### (.*$)/gim, '<h5>$1</h5>');
        html = html.replace(/^#### (.*$)/gim, '<h4>$1</h4>');
        html = html.replace(/^### (.*$)/gim, '<h3>$1</h3>');
        html = html.replace(/^## (.*$)/gim, '<h2>$1</h2>');
        html = html.replace(/^# (.*$)/gim, '<h1>$1</h1>');

        // Bold and italics
        html = html.replace(/\*\*\*(.*?)\*\*\*/g, '<strong><em>$1</em></strong>');
        html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        html = html.replace(/\*(.*?)\*/g, '<em>$1</em>');

        // Blockquotes
        html = html.replace(/^\> (.*$)/gim, '<blockquote>$1</blockquote>');

        // Images ![alt](url)
        html = html.replace(/!\[(.*?)\]\((.*?)\)/g, '<img alt="$1" src="$2">');

        // Links [text](url)
        html = html.replace(/\[(.*?)\]\((.*?)\)/g, '<a href="$2" target="_blank">$1</a>');

        // Inline code `code`
        html = html.replace(/`(.*?)`/g, '<code>$1</code>');

        // Unordered lists
        html = html.replace(/^\s*[\-\*] (.*$)/gim, '<li>$1</li>');
        html = html.replace(/(<li>.*<\/li>)/gims, '<ul>$1</ul>');

        // Line breaks
        html = html.replace(/\n/g, '<br>');

        livePreview.innerHTML = html;
    }

    if (markdownInput) {
        // Render once on load (in case of validation errors re-rendering the form)
        renderLivePreview(markdownInput.value);

        // Update preview on every keystroke
        markdownInput.addEventListener('input', function () {
            renderLivePreview(markdownInput.value);
        });
    }

    /* ---------------------------------------------------
       FILE UPLOAD -> Load file content into textarea
       so the live preview also updates for uploaded files.
    --------------------------------------------------- */
    if (fileInput) {
        fileInput.addEventListener('change', function () {
            const file = fileInput.files[0];
            if (!file) return;

            const reader = new FileReader();
            reader.onload = function (e) {
                markdownInput.value = e.target.result;
                renderLivePreview(markdownInput.value);
            };
            reader.readAsText(file);
        });
    }

    /* ---------------------------------------------------
       CLEAR BUTTON
    --------------------------------------------------- */
    if (clearBtn) {
        clearBtn.addEventListener('click', function () {
            markdownInput.value = '';
            if (fileInput) fileInput.value = '';
            renderLivePreview('');
        });
    }

    /* ---------------------------------------------------
       COPY HTML BUTTON
    --------------------------------------------------- */
    if (copyBtn) {
        copyBtn.addEventListener('click', function () {
            const codeBlock = document.getElementById('html-code');
            navigator.clipboard.writeText(codeBlock.innerText).then(function () {
                copyBtn.innerHTML = '<i class="bi bi-check-lg"></i> Copied!';
                setTimeout(function () {
                    copyBtn.innerHTML = '<i class="bi bi-clipboard"></i> Copy';
                }, 2000);
            });
        });
    }

    /* ---------------------------------------------------
       DOWNLOAD HTML BUTTON
    --------------------------------------------------- */
    if (downloadBtn) {
        downloadBtn.addEventListener('click', function (e) {
            e.preventDefault();
            const rawHtml = document.getElementById('raw-html-data').value;

            const fullHtmlDoc = `<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>Converted HTML</title></head>
<body>
${rawHtml}
</body>
</html>`;

            const blob = new Blob([fullHtmlDoc], { type: 'text/html' });
            const url = URL.createObjectURL(blob);

            const a = document.createElement('a');
            a.href = url;
            a.download = 'converted.html';
            document.body.appendChild(a);
            a.click();
            document.body.removeChild(a);
            URL.revokeObjectURL(url);
        });
    }

});
