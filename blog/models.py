from django.db import models
from django import forms
from wagtail.models import Page, Orderable
from modelcluster.fields import ParentalKey, ParentalManyToManyField
from modelcluster.contrib.taggit import ClusterTaggableManager
from taggit.models import TaggedItemBase
from wagtail.fields import RichTextField
from wagtail.admin.panels import MultiFieldPanel, FieldPanel
from wagtail.snippets.models import register_snippet
from wagtail.search import index

# Create your models here.

class BlogIndexPage(Page):
    intro = RichTextField()


    content_panels = Page.content_panels + ["intro"]

    def get_context(self, request):
        context = super().get_context(request)
        blogpages = self.get_children().live().order_by('-first_published_at')
        context['blogpages'] = blogpages
        return context
    

class BlogPageTag(TaggedItemBase):
    content_object = ParentalKey(
        'BlogPage',
        related_name='tagged_items',
        on_delete=models.CASCADE
    )


class BlogTagIndexPage(Page):
    def get_context(self, request,):
        tag = request.GET.get('tag')
        blogpages = BlogPage.objects.filter(tags__name=tag)

        context = super().get_context(request)
        context['blogpages'] = blogpages
        return context


class BlogPage(Page):
    date = models.DateField("post date")
    intro = models.CharField(max_length=250)
    body = RichTextField(blank=True)

    #blog author 
    authors = ParentalManyToManyField('blog.Author', blank=True)


    #blog tagg
    tags = ClusterTaggableManager(through=BlogPageTag, blank=True)

    #search item 
    search_fields = Page.search_fields + [
        index.SearchField('intro'),
        index.SearchField('body'),
    ]

    #get first pictures in gallery for blog post 
    def main_image(self):
        gallery_item = self.gallery_images.first()
        if gallery_item:
            return gallery_item.image
        else:
            return None



    content_panels = Page.content_panels + [
        MultiFieldPanel(["date", 
                         FieldPanel("authors", 
                                    widget=forms.CheckboxSelectMultiple),
                                    #tag items 
                                    "tags",
                                    ],
                                      heading="blog information"),
        "intro", "body","gallery_images"
        ]
    
    


#create set of pictures for specific post
class BlogPageGalleryimage(Orderable):
    page = ParentalKey(
        BlogPage,
        on_delete=models.CASCADE,
        related_name='gallery_images'
    )
    image = models.ForeignKey(
        'wagtailimages.Image',
        on_delete=models.CASCADE,
        related_name='+'
    )
    caption = models.CharField(blank=True, max_length=250)

    panels = ["image", "caption"]




#use snnipt in the wagtails to use the class as not include the hirearchy Tree structures 
@register_snippet
class Author(models.Model):
    name = models.CharField(max_length=255)
    author_image = models.ForeignKey(
         'wagtailimages.Image',
         on_delete=models.SET_NULL,
         blank=True,
         null=True,
         related_name='+'
    )
    panles = ["name","author_image"]

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = 'Authors'