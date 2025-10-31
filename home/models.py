from django.db import models
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel, MultiFieldPanel

# Create your models here.


class HomePage(Page):
    image = models.ForeignKey(
        "wagtailimages.Image",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='+',
        help_text="HomePage Image"
    )
    hero_text = models.CharField(
        max_length=255,
        blank=True,
        help_text="Write an Intriduction for this site!",
    )
    hero_cta = models.CharField(
        max_length=255,
        verbose_name='Hero CTA',
        blank=True,
        help_text="text To Display on Call to Action",
    )

    hero_cta_link = models.ForeignKey(
        "wagtailcore.Page",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        verbose_name='Hero cta Link',
        help_text='Choose a page to link to for the Call to Action',
        
    )

    body = RichTextField(blank=True)
    #in this step modify the content panles
    content_panels = Page.content_panels + [
            MultiFieldPanel(
                [
                    FieldPanel("image"),
                    FieldPanel("hero_text"),
                    FieldPanel("hero_cta"),
                    FieldPanel("hero_cta_link"),

                ],
                heading="Heor section",
            ),
            FieldPanel("body"),
    ]