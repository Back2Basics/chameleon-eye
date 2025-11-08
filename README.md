# chameleon-eye
Result will render a toggle switch with HTMX support, ARIA attributes, and error handling.
could be as easy as in your template.html file put:
### {{ toggle_switch arg1 arg2 }}

What you'll want is:
* a Class Based View with a put() and delete() method (suggested to use the https standards ppl)
* a URL path pointing to that class base view (yes it's possible to have two functions with two URL's but why.)
* ```pip install chameleon-eye``` (eventually I'll learn to package this thing)
* add "chameleon_eye" to your INSTALLED_APPS
* in your template load chameleon eye {{load chameleon-eye}} and start using HTMX if you haven’t already - it’s awesome
And you'll be able to use full featured toggle switches like so.

```
{{ toggle_switch arg1 arg2 checked=False endpoint_url="" url_name="app:path_name” url_args=None url_kwargs=None http_method="put" target="" swap="outerHTML" aria_label="" aria_description="" error_message="" extra_classes="" **kwargs }}
```

Or what I do is simplify it by subclassing it because I want simpler use cases.

put this part in to <appname>/templatetags/my_component.py
```
# look out for three places below to change your code.

from django import template
from django.utils.translation import gettext as _
from chameleon_eye.templatetags.chameleon_eye import toggle_switch

register = template.Library()


@register.simple_tag(takes_context=True)
def toggle_switch_for_my_usecase(context, thing, group_of_things):
    """
    Specialized toggle switch for my_usecase with built-in i18n.
    """
    is_included = thing.id in group_of_things
    url_name = "<your_app>:<your_endpoint_name>"  # class based views are recommended but you could use two functions if you choose to be a ruffian.

    if is_included:
        http_method = "delete"
        aria_label = _("Remove %(name)s from thing") % {'name': thing.name}  # change this label to fit your usecase
        aria_description = _("Currently included. Toggle to remove.")
        error_message = _("Failed to remove. Please try again.")
    else:
        http_method = "put"
        aria_label = _("Add %(name)s to thing") % {'name': thing.name} # change this label to fit your usecase
        aria_description = _("Currently not included. Toggle to add.")
        error_message = _("Failed to add. Please try again.")

    return toggle_switch(
        context,
        checked=is_included,
        url_name=url_name,
        url_kwargs={'other_thing': "other_thing_value"},
        http_method=http_method,
        aria_label=aria_label,
        aria_description=aria_description,
        error_message=error_message
    )
```

then you can change two things.
* instead of "load chameleon-eye"
```{% load my_component %}```   

* and run this much simpler version instead in your html template
```{% toggle_switch_for_my_usecase thing group_of_things %}```


