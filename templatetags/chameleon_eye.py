from django import template
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils.translation import gettext as _

register = template.Library()


@register.inclusion_tag('toggle_switch.html', takes_context=True)
def toggle_switch(context, checked=False, endpoint_url="", url_name="", url_args=None, url_kwargs=None,
                  http_method="put", target="", swap="outerHTML",
                  aria_label="", aria_description="",
                  error_message="", extra_classes="", **kwargs):
    """
    Render a toggle switch component with HTMX support, ARIA attributes, and error handling.
    Requires:
    * HTMX loaded
    * a url_path -> a class-based-view with delete() and put() endpoints.  pass that to url_name


    Args:
        checked: Initial state of the toggle
        endpoint_url: Direct URL endpoint (use this OR url_name)
        url_name: Django URL name to reverse
        url_args: Positional arguments for URL reversal
        url_kwargs: Keyword arguments for URL reversal
        http_method: HTTP method ('put' or 'delete')
        target: HTMX target selector
        swap: HTMX swap strategy
        aria_label: Accessible label for screen readers
        aria_description: Additional description for screen readers
        error_message: Custom error message to display on failure
        extra_classes: Additional CSS classes for the wrapper
    """
    template = 'chameleon_eye/toggle_switch.html'

    # Handle URL resolution
    if url_name:
        url_kwargs = url_kwargs or {}
        url_args = url_args or []
        endpoint_url = reverse(url_name, args=url_args, kwargs=url_kwargs)

    # Default error message if not provided
    if not error_message:
        error_message = _("Failed to update. Please try again.")

    rv = {
        'checked': checked,
        'endpoint_url': endpoint_url,
        'http_method': http_method.lower(),
        'target': target,
        'swap': swap,
        'csrf_token': context['csrf_token'],
        'aria_label': aria_label,
        'aria_description': aria_description,
        'error_message': error_message,
        'extra_classes': extra_classes,
        'extra_attrs': kwargs,
    }

    return render_to_string(template, context=rv, request=context['request'])


@register.filter
def as_kwargs(value, key):
    """Convert a value to a dictionary with the given key."""
    return {key: value}
